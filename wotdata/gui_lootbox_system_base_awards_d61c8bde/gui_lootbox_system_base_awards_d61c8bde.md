# gui.lootbox_system.base.awards runtime API

- Module: gui.lootbox_system.base.awards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:23Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.lootbox_system.base.awards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Currency", 
    "IItemsCache", 
    "Money", 
    "ZERO_MONEY", 
    "_addLockedStyleForVehicle", 
    "_getCompensationValue", 
    "_logger", 
    "absolute_import", 
    "addCompensation", 
    "dependency", 
    "getCustomizationItem", 
    "logging", 
    "preformatRewardsInfo", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.lootbox_system.base.awards.Currency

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

### gui.lootbox_system.base.awards.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Currency"
}

### gui.lootbox_system.base.awards.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Currency"
}

### gui.lootbox_system.base.awards.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Currency"
}

### gui.lootbox_system.base.awards.IItemsCache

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

### gui.lootbox_system.base.awards.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

### gui.lootbox_system.base.awards.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

### gui.lootbox_system.base.awards.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

### gui.lootbox_system.base.awards.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

### gui.lootbox_system.base.awards.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

### gui.lootbox_system.base.awards.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

### gui.lootbox_system.base.awards.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

### gui.lootbox_system.base.awards.Money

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

### gui.lootbox_system.base.awards.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

### gui.lootbox_system.base.awards._addLockedStyleForVehicle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.awards._getCompensationValue

- Kind: function
- Signature: (vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.awards._logger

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

### gui.lootbox_system.base.awards.addCompensation

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.awards.getCustomizationItem

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.awards.preformatRewardsInfo

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.awards.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.awards.viewvalues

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

- gui.lootbox_system.base.awards.Currency — DECLARES_METHOD → gui.lootbox_system.base.awards.Currency.convertExternal (Runtime class dictionary)
- gui.lootbox_system.base.awards.Currency — DECLARES_METHOD → gui.lootbox_system.base.awards.Currency.currencyExternalName (Runtime class dictionary)
- gui.lootbox_system.base.awards.Currency — DECLARES_METHOD → gui.lootbox_system.base.awards.Currency.currencyInternalName (Runtime class dictionary)
- gui.lootbox_system.base.awards.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lootbox_system.base.awards.IItemsCache — DECLARES_METHOD → gui.lootbox_system.base.awards.IItemsCache.fini (Runtime class dictionary)
- gui.lootbox_system.base.awards.IItemsCache — DECLARES_METHOD → gui.lootbox_system.base.awards.IItemsCache.init (Runtime class dictionary)
- gui.lootbox_system.base.awards.IItemsCache — DECLARES_METHOD → gui.lootbox_system.base.awards.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.lootbox_system.base.awards.IItemsCache — DECLARES_METHOD → gui.lootbox_system.base.awards.IItemsCache.update (Runtime class dictionary)
- gui.lootbox_system.base.awards.IItemsCache — DECLARES_PROPERTY → gui.lootbox_system.base.awards.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.lootbox_system.base.awards.IItemsCache — DECLARES_PROPERTY → gui.lootbox_system.base.awards.IItemsCache.items (Runtime property descriptor)
- gui.lootbox_system.base.awards.IItemsCache — DECLARES_PROPERTY → gui.lootbox_system.base.awards.IItemsCache.waitForSync (Runtime property descriptor)
- gui.lootbox_system.base.awards.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money._Money__convert (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money._copy (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money._setValue (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.apply (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.copy (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.exchange (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.extractMoneyDict (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.get (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.getCurrency (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.getNegative (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.getPositive (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.getSetCurrencies (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.getShortage (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.getSignValue (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.hasMoney (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.isCompound (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.isCurrencyDefined (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.isDefined (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.isSet (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.items (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.iterallitems (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.iteritems (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.makeFrom (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.makeMoney (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.replace (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.replaceAll (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.toAbs (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.toDict (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.toDictsList (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.toMoneyTuple (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.toNonNegative (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_METHOD → gui.lootbox_system.base.awards.Money.toSignDict (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money — DECLARES_PROPERTY → gui.lootbox_system.base.awards.Money.bpcoin (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money — DECLARES_PROPERTY → gui.lootbox_system.base.awards.Money.credits (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money — DECLARES_PROPERTY → gui.lootbox_system.base.awards.Money.crystal (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money — DECLARES_PROPERTY → gui.lootbox_system.base.awards.Money.currencies (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money — DECLARES_PROPERTY → gui.lootbox_system.base.awards.Money.equipCoin (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money — DECLARES_PROPERTY → gui.lootbox_system.base.awards.Money.eventCoin (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money — DECLARES_PROPERTY → gui.lootbox_system.base.awards.Money.gold (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.awards — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.awards — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.lootbox_system.base.awards — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:23Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 57 relationships.
