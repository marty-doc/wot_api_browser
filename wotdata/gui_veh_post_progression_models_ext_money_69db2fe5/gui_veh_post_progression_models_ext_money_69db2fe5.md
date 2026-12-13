# gui.veh_post_progression.models.ext_money runtime API

- Module: gui.veh_post_progression.models.ext_money
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:58Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.models.ext_money

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "EXT_MONEY_UNDEFINED", 
    "EXT_MONEY_ZERO", 
    "EXT_MONEY_ZERO_CREDITS", 
    "ExtendedCurrency", 
    "ExtendedGuiItemEconomyCode", 
    "ExtendedMoney", 
    "GUI_ITEM_ECONOMY_CODE", 
    "Money", 
    "SoftException", 
    "_ALL_EXT", 
    "_FREE_XP", 
    "_VEH_XP", 
    "_XP", 
    "formatMoneyError", 
    "getFullXPFromXPPrice"
  ]
}

### gui.veh_post_progression.models.ext_money.CURRENCIES_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.ext_money.Currency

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

### gui.veh_post_progression.models.ext_money.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Currency"
}

### gui.veh_post_progression.models.ext_money.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Currency"
}

### gui.veh_post_progression.models.ext_money.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Currency"
}

### gui.veh_post_progression.models.ext_money.EXT_MONEY_UNDEFINED

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.ext_money.EXT_MONEY_ZERO

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.ext_money.EXT_MONEY_ZERO_CREDITS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.ext_money.ExtendedCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

### gui.veh_post_progression.models.ext_money.ExtendedGuiItemEconomyCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "COMPOUND_PRICE", 
    "MOD_PERSISTENT", 
    "MULTI_NOT_EMPTY", 
    "MULTI_NOT_EXISTS", 
    "MULTI_NOT_PURCHASED", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_FREE_XP", 
    "NOT_ENOUGH_VEH_XP", 
    "NOT_ENOUGH_XP", 
    "STEP_LOCKED", 
    "STEP_RECIEVED", 
    "STEP_RESTRICTED", 
    "XP_COMPOUND_PRICE"
  ], 
  "bases": [
    "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
  ]
}

### gui.veh_post_progression.models.ext_money.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.veh_post_progression.models.ext_money.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.ext_money.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.ext_money.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.ext_money.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.ext_money.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE"
}

### gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE"
}

### gui.veh_post_progression.models.ext_money.Money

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

### gui.veh_post_progression.models.ext_money.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

### gui.veh_post_progression.models.ext_money.SoftException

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

### gui.veh_post_progression.models.ext_money._FREE_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.veh_post_progression.models.ext_money._VEH_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.veh_post_progression.models.ext_money._XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.veh_post_progression.models.ext_money.formatMoneyError

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.models.ext_money.getFullXPFromXPPrice

- Kind: function
- Signature: (balance, price)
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

- gui.veh_post_progression.models.ext_money.CURRENCIES_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.Currency — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Currency.convertExternal (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Currency — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Currency.currencyExternalName (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Currency — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Currency.currencyInternalName (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.ExtendedCurrency — INHERITS → gui.shared.money.Currency (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.ExtendedGuiItemEconomyCode — INHERITS → gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money._Money__convert (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money._copy (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money._setValue (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.apply (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.copy (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.exchange (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.extractMoneyDict (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.get (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.getCurrency (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.getNegative (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.getPositive (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.getSetCurrencies (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.getShortage (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.getSignValue (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.hasMoney (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.isCompound (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.isCurrencyDefined (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.isDefined (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.isSet (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.items (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.iterallitems (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.iteritems (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.makeFrom (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.makeMoney (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.replace (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.replaceAll (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.toAbs (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.toDict (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.toDictsList (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.toNonNegative (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_METHOD → gui.veh_post_progression.models.ext_money.Money.toSignDict (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.Money.bpcoin (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.Money.credits (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.Money.crystal (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.Money.currencies (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.Money.equipCoin (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.Money.eventCoin (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money — DECLARES_PROPERTY → gui.veh_post_progression.models.ext_money.Money.gold (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:58Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 62 relationships.
