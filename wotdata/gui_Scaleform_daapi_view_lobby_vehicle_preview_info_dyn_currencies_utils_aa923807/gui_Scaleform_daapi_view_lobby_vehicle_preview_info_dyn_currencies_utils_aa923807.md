# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:24Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "Currency", 
    "CurrencyBP", 
    "DynMoney", 
    "IItemsCache", 
    "Money", 
    "SoftException", 
    "WDR_CURRENCY", 
    "_BUY_PRODUCT_USING_DYN", 
    "_DYN_CURRENCIES", 
    "_getUserDynCurrency", 
    "_getUserMoney", 
    "_mayObtainForDynCurrency", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher", 
    "first", 
    "getBuyProductMethod", 
    "getMoney", 
    "getUserMoney", 
    "isCurrency", 
    "isDynCurrency", 
    "isDynMoney", 
    "isMoney", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "separatePrice", 
    "showBuyProductOverlay", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.CurrencyBP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BIT", 
    "TALER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "get", 
    "getCurrency", 
    "isDefined"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.getCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.WDR_CURRENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils._getUserDynCurrency

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils._getUserMoney

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils._mayObtainForDynCurrency

- Kind: function
- Signature: (money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.getBuyProductMethod

- Kind: function
- Signature: (money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.getMoney

- Kind: function
- Signature: (price, dynPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.getUserMoney

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.isCurrency

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.isDynCurrency

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.isDynMoney

- Kind: function
- Signature: (money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.isMoney

- Kind: function
- Signature: (money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.mayObtainForMoney

- Kind: function
- Signature: (money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.mayObtainWithMoneyExchange

- Kind: function
- Signature: (money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.separatePrice

- Kind: function
- Signature: (price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.showBuyProductOverlay

- Kind: function
- Signature: (params=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.viewitems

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

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.CurrencyBP — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:24Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 63 relationships.
