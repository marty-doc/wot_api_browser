# gui.impl.lobby.tank_setup.dialogs.need_repair runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.need_repair
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:38Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.need_repair

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BuyAndExchange", 
    "BuyAndExchangeStateEnum", 
    "ExchangeContentResult", 
    "Money", 
    "NeedRepair", 
    "NeedRepairBottomContent", 
    "NeedRepairBottomContentType", 
    "NeedRepairModel", 
    "R", 
    "ViewSettings", 
    "typing"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BuyAndExchange__acceptShouldDisabled", 
    "_BuyAndExchange__exchange", 
    "_BuyAndExchange__getExchangePanelState", 
    "_BuyAndExchange__price", 
    "_BuyAndExchange__setLacksMoney", 
    "_BuyAndExchange__stateMachine", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyAccept", 
    "_buyNotRequiredAccept", 
    "_createExchangeContent", 
    "_exchangeComplete", 
    "_exchangeContent", 
    "_finalize", 
    "_getCurrentDialogState", 
    "_getStartStateByStats", 
    "_initialize", 
    "_needExchange", 
    "_needItemsForExchange", 
    "_onAcceptClicked", 
    "_onInventoryResync", 
    "_onLoading", 
    "_skipNeedExchangeState", 
    "_stateToContent", 
    "_transitToExchange", 
    "_updatePrice", 
    "createToolTipContent", 
    "stateChanged"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__exchange

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__setLacksMoney

- Kind: method
- Signature: (self, lacksMoney, currencyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lacksMoney", 
      "currencyType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._buyAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._createExchangeContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._getCurrentDialogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._getStartStateByStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._needExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._needItemsForExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._skipNeedExchangeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._transitToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._updatePrice

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange.stateChanged

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchangeStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ExchangeContentResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INVALID_VALUE", 
    "IS_OK", 
    "SERVER_ERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money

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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money", 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_NeedRepair__calculateRepairPercentage", 
    "_NeedRepair__getPrice", 
    "_NeedRepair__repairClazz", 
    "_NeedRepair__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onAccept", 
    "_onCancel", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._NeedRepair__calculateRepairPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._NeedRepair__getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent.processAutoRepair

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "defPrice"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NOT_NEED_REPAIR", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/need_repair_bottom_content_type.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "dealPanel", 
    "getDealPanelType", 
    "getNeedRepairContentType", 
    "needRepairContent"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/need_repair_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/need_repair_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.getNeedRepairContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/need_repair_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.needRepairContent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ExchangeContentResult — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money._copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.apply (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.get (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.items (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.credits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.Money.gold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType — INHERITS → gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent.processAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent — INHERITS → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.getNeedRepairContentType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.needRepairContent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._NeedRepair__calculateRepairPercentage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._NeedRepair__getPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onCancel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:38Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 103 relationships.
