# gui.impl.auxiliary.exchanger runtime API

- Module: gui.impl.auxiliary.exchanger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:51Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.impl.auxiliary.exchanger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Currency", 
    "ExchangeCreditsSubmitter", 
    "ExchangeSubmitterBase", 
    "Exchanger", 
    "GoldToCreditsExchanger", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "_TYPE_TO_SUBMITTER_MAP", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### gui.impl.auxiliary.exchanger.Currency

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

### gui.impl.auxiliary.exchanger.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.Currency", 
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

### gui.impl.auxiliary.exchanger.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.Currency", 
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

### gui.impl.auxiliary.exchanger.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.Currency", 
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

### gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExchangeCreditsSubmitter__exchangeRatesProvider", 
    "_ExchangeCreditsSubmitter__itemsCache", 
    "calculateFromItemCount", 
    "calculateToItemCount", 
    "exchangeRate", 
    "getCurrentRate", 
    "getDefaultRate", 
    "submit"
  ], 
  "bases": [
    "gui.impl.auxiliary.exchanger.ExchangeSubmitterBase"
  ]
}

### gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.calculateFromItemCount

- Kind: method
- Signature: (self, toExchangeAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toExchangeAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.calculateToItemCount

- Kind: method
- Signature: (self, fromExchangeAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromExchangeAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter"
}

### gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.getCurrentRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.getDefaultRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.submit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.exchanger.ExchangeSubmitterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "calculateFromItemCount", 
    "calculateToItemCount", 
    "getCurrentRate", 
    "getDefaultRate", 
    "submit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.calculateFromItemCount

- Kind: method
- Signature: (self, toExchangeAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toExchangeAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.calculateToItemCount

- Kind: method
- Signature: (self, fromExchangeAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromExchangeAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.getCurrentRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.getDefaultRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.submit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fromItemCount", 
      "withConfirm", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.Exchanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Exchanger__fromItemType", 
    "_Exchanger__submitter", 
    "_Exchanger__toItemType", 
    "calculateFromItemCount", 
    "calculateToItemCount", 
    "getCurrentRate", 
    "getDefaultRate", 
    "onUpdated", 
    "tryExchange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.exchanger.Exchanger.calculateFromItemCount

- Kind: method
- Signature: (self, toItemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.Exchanger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toItemCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.Exchanger.calculateToItemCount

- Kind: method
- Signature: (self, fromItemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.Exchanger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromItemCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.Exchanger.getCurrentRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.Exchanger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.Exchanger.getDefaultRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.Exchanger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/exchanger.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.Exchanger.tryExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.Exchanger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.exchanger.GoldToCreditsExchanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GoldToCreditsExchanger__exchangeRatesProvider", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.impl.auxiliary.exchanger.GoldToCreditsExchanger._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.GoldToCreditsExchanger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.GoldToCreditsExchanger._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.GoldToCreditsExchanger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.GoldToCreditsExchanger._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.GoldToCreditsExchanger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rateType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.auxiliary.exchanger.IItemsCache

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

### gui.impl.auxiliary.exchanger.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.exchanger.IItemsCache"
}

### gui.impl.auxiliary.exchanger.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.IItemsCache", 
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

### gui.impl.auxiliary.exchanger.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.IItemsCache", 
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

### gui.impl.auxiliary.exchanger.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.exchanger.IItemsCache"
}

### gui.impl.auxiliary.exchanger.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.IItemsCache", 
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

### gui.impl.auxiliary.exchanger.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.exchanger.IItemsCache", 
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

### gui.impl.auxiliary.exchanger.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.exchanger.IItemsCache"
}

### gui.impl.auxiliary.exchanger._logger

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

### gui.impl.auxiliary.exchanger.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.exchanger.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.auxiliary.exchanger.Currency — DECLARES_METHOD → gui.impl.auxiliary.exchanger.Currency.convertExternal (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.Currency — DECLARES_METHOD → gui.impl.auxiliary.exchanger.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.Currency — DECLARES_METHOD → gui.impl.auxiliary.exchanger.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.calculateFromItemCount (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.calculateToItemCount (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.getCurrentRate (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.getDefaultRate (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.submit (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter — DECLARES_PROPERTY → gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter.exchangeRate (Runtime property descriptor)
- gui.impl.auxiliary.exchanger.ExchangeCreditsSubmitter — INHERITS → gui.impl.auxiliary.exchanger.ExchangeSubmitterBase (Runtime class __bases__)
- gui.impl.auxiliary.exchanger.ExchangeSubmitterBase — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.calculateFromItemCount (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeSubmitterBase — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.calculateToItemCount (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeSubmitterBase — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.getCurrentRate (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeSubmitterBase — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.getDefaultRate (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeSubmitterBase — DECLARES_METHOD → gui.impl.auxiliary.exchanger.ExchangeSubmitterBase.submit (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.ExchangeSubmitterBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.exchanger.Exchanger — DECLARES_METHOD → gui.impl.auxiliary.exchanger.Exchanger.calculateFromItemCount (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.Exchanger — DECLARES_METHOD → gui.impl.auxiliary.exchanger.Exchanger.calculateToItemCount (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.Exchanger — DECLARES_METHOD → gui.impl.auxiliary.exchanger.Exchanger.getCurrentRate (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.Exchanger — DECLARES_METHOD → gui.impl.auxiliary.exchanger.Exchanger.getDefaultRate (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.Exchanger — DECLARES_METHOD → gui.impl.auxiliary.exchanger.Exchanger.tryExchange (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.Exchanger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.exchanger.GoldToCreditsExchanger — DECLARES_METHOD → gui.impl.auxiliary.exchanger.GoldToCreditsExchanger._errorHandler (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.GoldToCreditsExchanger — DECLARES_METHOD → gui.impl.auxiliary.exchanger.GoldToCreditsExchanger._request (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.GoldToCreditsExchanger — DECLARES_METHOD → gui.impl.auxiliary.exchanger.GoldToCreditsExchanger._successHandler (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.GoldToCreditsExchanger — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.auxiliary.exchanger.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.auxiliary.exchanger.IItemsCache — DECLARES_METHOD → gui.impl.auxiliary.exchanger.IItemsCache.fini (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.IItemsCache — DECLARES_METHOD → gui.impl.auxiliary.exchanger.IItemsCache.init (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.IItemsCache — DECLARES_METHOD → gui.impl.auxiliary.exchanger.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.IItemsCache — DECLARES_METHOD → gui.impl.auxiliary.exchanger.IItemsCache.update (Runtime class dictionary)
- gui.impl.auxiliary.exchanger.IItemsCache — DECLARES_PROPERTY → gui.impl.auxiliary.exchanger.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.auxiliary.exchanger.IItemsCache — DECLARES_PROPERTY → gui.impl.auxiliary.exchanger.IItemsCache.items (Runtime property descriptor)
- gui.impl.auxiliary.exchanger.IItemsCache — DECLARES_PROPERTY → gui.impl.auxiliary.exchanger.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.auxiliary.exchanger.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.auxiliary.exchanger — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.auxiliary.exchanger — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.auxiliary.exchanger — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.auxiliary.exchanger — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:51Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 44 relationships.
