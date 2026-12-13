# gui.shared.economics runtime API

- Module: gui.shared.economics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:00Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.shared.economics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ActualPrice", 
    "Currency", 
    "Money", 
    "_DisplayPrice", 
    "absolute_import", 
    "calcRentPackages", 
    "calcVehicleRestorePrice", 
    "division", 
    "getActionPrc", 
    "getGUIPrice", 
    "getPremiumCostActionPrc", 
    "getVehicleRestorePrice", 
    "makeRentID", 
    "namedtuple", 
    "round_py2_style_int", 
    "typing"
  ]
}

### gui.shared.economics.ActualPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY_PRICE", 
    "RENT_PRICE", 
    "RESTORE_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.economics.Currency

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

### gui.shared.economics.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Currency"
}

### gui.shared.economics.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Currency"
}

### gui.shared.economics.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Currency"
}

### gui.shared.economics.Money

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

### gui.shared.economics.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics.Money"
}

### gui.shared.economics._DisplayPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PriceTuple(type, cost)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cost", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.economics._DisplayPrice._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.economics._DisplayPrice"
}

### gui.shared.economics._DisplayPrice._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PriceTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.economics._DisplayPrice"
}

### gui.shared.economics._DisplayPrice._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PriceTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.economics._DisplayPrice"
}

### gui.shared.economics._DisplayPrice.cost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics._DisplayPrice"
}

### gui.shared.economics._DisplayPrice.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics._DisplayPrice"
}

### gui.shared.economics.calcRentPackages

- Kind: function
- Signature: (vehicle, proxy, rentalsController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.economics.calcVehicleRestorePrice

- Kind: function
- Signature: (defaultPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.economics.getActionPrc

- Kind: function
- Signature: (price, defaultPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.economics.getGUIPrice

- Kind: function
- Signature: (item, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.economics.getPremiumCostActionPrc

- Kind: function
- Signature: (discounts, packet, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.economics.getVehicleRestorePrice

- Kind: function
- Signature: (defaultBuyPrice, exchangeRate, sellPriceFactor, sellToRestoreFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.economics.makeRentID

- Kind: function
- Signature: (rentType, packageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.economics.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.economics.round_py2_style_int

- Kind: function
- Signature: (number)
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

- gui.shared.economics.ActualPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.economics.Currency — DECLARES_METHOD → gui.shared.economics.Currency.convertExternal (Runtime class dictionary)
- gui.shared.economics.Currency — DECLARES_METHOD → gui.shared.economics.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.economics.Currency — DECLARES_METHOD → gui.shared.economics.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.economics.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money._Money__convert (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money._copy (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money._setValue (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.apply (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.copy (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.exchange (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.get (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.getCurrency (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.getNegative (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.getPositive (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.getShortage (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.getSignValue (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.hasMoney (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.isCompound (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.isDefined (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.isSet (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.items (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.iterallitems (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.iteritems (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.makeFrom (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.makeMoney (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.replace (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.replaceAll (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.toAbs (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.toDict (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.toDictsList (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.toNonNegative (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_METHOD → gui.shared.economics.Money.toSignDict (Runtime class dictionary)
- gui.shared.economics.Money — DECLARES_PROPERTY → gui.shared.economics.Money.bpcoin (Runtime property descriptor)
- gui.shared.economics.Money — DECLARES_PROPERTY → gui.shared.economics.Money.credits (Runtime property descriptor)
- gui.shared.economics.Money — DECLARES_PROPERTY → gui.shared.economics.Money.crystal (Runtime property descriptor)
- gui.shared.economics.Money — DECLARES_PROPERTY → gui.shared.economics.Money.currencies (Runtime property descriptor)
- gui.shared.economics.Money — DECLARES_PROPERTY → gui.shared.economics.Money.equipCoin (Runtime property descriptor)
- gui.shared.economics.Money — DECLARES_PROPERTY → gui.shared.economics.Money.eventCoin (Runtime property descriptor)
- gui.shared.economics.Money — DECLARES_PROPERTY → gui.shared.economics.Money.gold (Runtime property descriptor)
- gui.shared.economics.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.economics._DisplayPrice — DECLARES_METHOD → gui.shared.economics._DisplayPrice._asdict (Runtime class dictionary)
- gui.shared.economics._DisplayPrice — DECLARES_METHOD → gui.shared.economics._DisplayPrice._make (Runtime class dictionary)
- gui.shared.economics._DisplayPrice — DECLARES_METHOD → gui.shared.economics._DisplayPrice._replace (Runtime class dictionary)
- gui.shared.economics._DisplayPrice — DECLARES_PROPERTY → gui.shared.economics._DisplayPrice.cost (Runtime property descriptor)
- gui.shared.economics._DisplayPrice — DECLARES_PROPERTY → gui.shared.economics._DisplayPrice.type (Runtime property descriptor)
- gui.shared.economics._DisplayPrice — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.economics — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:00Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 54 relationships.
