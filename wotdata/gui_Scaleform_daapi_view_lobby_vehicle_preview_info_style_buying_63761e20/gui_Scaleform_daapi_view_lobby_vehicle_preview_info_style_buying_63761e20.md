# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:26Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "Currency", 
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "ExchangeCreditsWebProductMeta", 
    "I18nConfirmDialogMeta", 
    "IItemsCache", 
    "Money", 
    "SoftException", 
    "StyleBuyingProcessor", 
    "_buyRequestConfirmation", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "dyn_utils", 
    "formatPrice", 
    "showBuyGoldForBundle", 
    "showBuyProductOverlay", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.DIALOG_BUTTON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getItemIconType", 
    "_getSubmitterType", 
    "getEventType", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta._getItemIconType

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.I18nConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.SoftException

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_StyleBuyingProcessor__buy", 
    "_StyleBuyingProcessor__itemsCache", 
    "_StyleBuyingProcessor__obtainByDynamicCurrency", 
    "_StyleBuyingProcessor__obtainByOrdinaryCurrency", 
    "buy", 
    "mayObtain", 
    "setBuyParams", 
    "setConfiramtionKey", 
    "setStyle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__buy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByDynamicCurrency

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByOrdinaryCurrency

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.buy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.mayObtain

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setBuyParams

- Kind: method
- Signature: (self, buyParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setConfiramtionKey

- Kind: method
- Signature: (self, confirmationKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setStyle

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying._buyRequestConfirmation

- Kind: function
- Signature: (productName, priceStr, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.formatPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.showBuyGoldForBundle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.showBuyProductOverlay

- Kind: function
- Signature: (params=)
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

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.DIALOG_BUTTON_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta._getItemIconType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.I18nConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByDynamicCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByOrdinaryCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.mayObtain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setConfiramtionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:26Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 75 relationships.
