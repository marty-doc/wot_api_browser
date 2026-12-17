# gui.game_control.SoundEventChecker runtime API

- Module: gui.game_control.SoundEventChecker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:53Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.game_control.SoundEventChecker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Currency", 
    "IItemsCache", 
    "ISoundEventChecker", 
    "MONEY_UNDEFINED", 
    "Money", 
    "SoundEffectsId", 
    "SoundEventChecker", 
    "_EARN_MULTI_SOUNDS", 
    "_EARN_SINGLE_SOUNDS", 
    "_SPEND_MULTI_SOUNDS", 
    "_SPEND_SINGLE_SOUNDS", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "sf_lobby", 
    "viewitems"
  ]
}

### gui.game_control.SoundEventChecker.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.game_control.SoundEventChecker.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.SoundEventChecker.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.game_control.SoundEventChecker.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

### gui.game_control.SoundEventChecker.ISoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.SoundEventChecker.ISoundEventChecker.lockPlayingSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.ISoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.ISoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.ISoundEventChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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

### gui.game_control.SoundEventChecker.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.SoundEventChecker.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

### gui.game_control.SoundEventChecker.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEffectsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACTIVATE_ADDITIONAL_BRIEFING", 
    "ACTIVATE_BATTLE_PAYMENTS", 
    "ACTIVATE_DEFENCE_PERIOD", 
    "ACTIVATE_EVACUATION", 
    "ACTIVATE_HEAVY_TRUCKS", 
    "ACTIVATE_MILITARY_MANEUVERS", 
    "ACTIVATE_REQUISITION", 
    "ACTIVATE_SPECIALMISSION", 
    "ACTIVATE_TACTICAL_TRAINING", 
    "BATTLE_ROOM_TIMER_ALERT", 
    "CS_ANIMATION_DIVISION_DOWN", 
    "CS_ANIMATION_DIVISION_UP", 
    "CS_ANIMATION_DIVISION_UP_ALT", 
    "CS_ANIMATION_LEAGUE_DOWN", 
    "CS_ANIMATION_LEAGUE_UP", 
    "DEACTIVATE_DEFENCE_PERIOD", 
    "DYN_SQUAD_STARTING_DYNAMIC_PLATOON", 
    "EARN_CREDITS", 
    "EARN_CREDITS_GOLD", 
    "EARN_CRYSTAL", 
    "EARN_DEFAULT_SOUND", 
    "EARN_EQUIP_COIN", 
    "EARN_EVENT_COIN", 
    "EARN_GOLD", 
    "END_BUILDING_PROCESS_POSTFIX", 
    "ENEMY_DIRECTION_HOVER", 
    "ENEMY_DIRECTION_SELECTED", 
    "FORT_CLAN_WAR_DECLARED", 
    "MY_DIRECTION_SELECTED", 
    "RUDY_DOG", 
    "SELECT_RADIAL_BUTTON", 
    "SPEND_CREDITS", 
    "SPEND_CREDITS_GOLD", 
    "SPEND_CRYSTAL", 
    "SPEND_DEFAULT_SOUND", 
    "SPEND_EVENT_COIN", 
    "SPEND_GOLD", 
    "TRANSPORT_APPROVE", 
    "TRANSPORT_ENTER", 
    "TRANSPORT_EXIT", 
    "TRANSPORT_FIRST_STEP", 
    "TRANSPORT_NEXT_STEP", 
    "_FORT_CLAN_WAR_RESULT_PREFIX", 
    "getEndBuildingProcess", 
    "getFortClanWarResult"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.SoundEventChecker.SoundEffectsId.getEndBuildingProcess

- Kind: method
- Signature: (cls, buildingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEffectsId", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "buildingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/SoundEffectsId.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEffectsId.getFortClanWarResult

- Kind: method
- Signature: (cls, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEffectsId", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResult"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/SoundEffectsId.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SoundEventChecker__getSoundID", 
    "_SoundEventChecker__onStatsChanged", 
    "_SoundEventChecker__playAllSounds", 
    "_SoundEventChecker__playSound", 
    "_SoundEventChecker__stop", 
    "app", 
    "itemsCache", 
    "lockPlayingSounds", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISoundEventChecker"
  ]
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__getSoundID

- Kind: method
- Signature: (cls, currencies, singleSounds, multiSounds, defSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "currencies", 
      "singleSounds", 
      "multiSounds", 
      "defSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__onStatsChanged

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playAllSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playSound

- Kind: method
- Signature: (self, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

### gui.game_control.SoundEventChecker.SoundEventChecker.lockPlayingSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.SoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/game_control/SoundEventChecker.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.SoundEventChecker.g_clientUpdateManager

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

### gui.game_control.SoundEventChecker.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

### gui.game_control.SoundEventChecker.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.SoundEventChecker.Currency — DECLARES_METHOD → gui.game_control.SoundEventChecker.Currency.convertExternal (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency — DECLARES_METHOD → gui.game_control.SoundEventChecker.Currency.currencyExternalName (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency — DECLARES_METHOD → gui.game_control.SoundEventChecker.Currency.currencyInternalName (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_METHOD → gui.game_control.SoundEventChecker.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_METHOD → gui.game_control.SoundEventChecker.IItemsCache.init (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_METHOD → gui.game_control.SoundEventChecker.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_METHOD → gui.game_control.SoundEventChecker.IItemsCache.update (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.IItemsCache.items (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.SoundEventChecker.ISoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.ISoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.ISoundEventChecker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money._Money__convert (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money._copy (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money._setValue (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.apply (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.copy (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.exchange (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.extractMoneyDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.get (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getCurrency (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getNegative (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getPositive (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getSetCurrencies (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getShortage (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.getSignValue (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.hasMoney (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.isCompound (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.isCurrencyDefined (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.isDefined (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.isSet (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.items (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.iterallitems (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.iteritems (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.makeFrom (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.makeMoney (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.replace (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.replaceAll (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toAbs (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toDictsList (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toMoneyTuple (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toNonNegative (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_METHOD → gui.game_control.SoundEventChecker.Money.toSignDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.bpcoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.credits (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.crystal (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.currencies (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.equipCoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.eventCoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.Money.gold (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.SoundEventChecker.SoundEffectsId — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEffectsId.getEndBuildingProcess (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEffectsId — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEffectsId.getFortClanWarResult (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEffectsId — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__getSoundID (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__onStatsChanged (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playAllSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playSound (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__stop (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.onDisconnected (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.onLobbyStarted (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_METHOD → gui.game_control.SoundEventChecker.SoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker — DECLARES_PROPERTY → gui.game_control.SoundEventChecker.SoundEventChecker.app (Runtime property descriptor)
- gui.game_control.SoundEventChecker.SoundEventChecker — INHERITS → skeletons.gui.game_control.ISoundEventChecker (Runtime class __bases__)
- gui.game_control.SoundEventChecker.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.game_control.SoundEventChecker — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.SoundEventChecker — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:53Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 75 relationships.
