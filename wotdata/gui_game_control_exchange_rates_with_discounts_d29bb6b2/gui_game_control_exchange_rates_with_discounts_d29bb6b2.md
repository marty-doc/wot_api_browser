# gui.game_control.exchange_rates_with_discounts runtime API

- Module: gui.game_control.exchange_rates_with_discounts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:28Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### gui.game_control.exchange_rates_with_discounts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "EXCHANGE_NAME_TO_GAME_PARAM_NAME", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "Event", 
    "EventManager", 
    "ExchangeRate", 
    "ExchangeRateWithDiscounts", 
    "ExchangeRatesWithDiscountsProvider", 
    "GoldExchangeRateWithDiscounts", 
    "IExchangeRateWithDiscounts", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "ILobbyContext", 
    "UNINITIALIZED_CACHE", 
    "XpTranslationRateWithDiscounts", 
    "_ExchangeRatesConfig", 
    "_filterTokensWithSubStr", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "g_clientUpdateManager", 
    "getCurrentTime", 
    "getExchangeRate", 
    "getRateNameFromCurrencies", 
    "logging", 
    "math", 
    "old_div", 
    "personal_discounts_helper", 
    "personal_discounts_parser", 
    "time_utils"
  ]
}

### gui.game_control.exchange_rates_with_discounts.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.exchange_rates_with_discounts.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.exchange_rates_with_discounts.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.game_control.exchange_rates_with_discounts.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.exchange_rates_with_discounts.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.EventManager"
}

### gui.game_control.exchange_rates_with_discounts.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExchangeRate(goldRateValue, resourceRateValue)

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.game_control.exchange_rates_with_discounts.ExchangeRate._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRate._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeRate object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRate._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeRate object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRate.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRate.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_EXCHANGE_NAME", 
    "_ExchangeRateWithDiscounts__createDiscounts", 
    "_ExchangeRateWithDiscounts__getDiscountTokens", 
    "_ExchangeRateWithDiscounts__isAnyUnlimitedDiscountAvailable", 
    "_ExchangeRateWithDiscounts__isPersonalDiscountTheBestDiscount", 
    "_ExchangeRateWithDiscounts__isPersonalLimitedDiscountAvailable", 
    "_ExchangeRateWithDiscounts__itemsCache", 
    "_ExchangeRateWithDiscounts__lobbyContext", 
    "_ExchangeRateWithDiscounts__onSettingsChanged", 
    "_ExchangeRateWithDiscounts__onTokensUpdate", 
    "_ExchangeRateWithDiscounts__personalLimitedDiscountInfo", 
    "_ExchangeRateWithDiscounts__personalLimitedDiscountRate", 
    "_allDiscounts", 
    "_commonServerDiscountInfo", 
    "_config", 
    "_exchangeRate", 
    "_exchangeRateUpdated", 
    "_getExchangeRateObject", 
    "_getRate", 
    "_invalidateCache", 
    "_ratesRequester", 
    "allPersonalLimitedDiscounts", 
    "bestPersonalDiscount", 
    "calculateExchange", 
    "calculateGoldToExchange", 
    "calculateResourceToExchange", 
    "commonServerDiscountRate", 
    "defaultRate", 
    "discountInfo", 
    "discountRate", 
    "exchangeDiscountPercent", 
    "fini", 
    "getExchangeRateName", 
    "init", 
    "isDiscountAvailable", 
    "isPersonalDiscountConfigEnabled", 
    "unlimitedDiscountInfo", 
    "unlimitedDiscountRate", 
    "unlimitedRateAfterMainDiscount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRateWithDiscounts"
  ]
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__createDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__getDiscountTokens

- Kind: method
- Signature: (self, tokenStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenStart"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isAnyUnlimitedDiscountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isPersonalDiscountTheBestDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isPersonalLimitedDiscountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__personalLimitedDiscountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__personalLimitedDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._allDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._commonServerDiscountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._exchangeRateUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._getExchangeRateObject

- Kind: method
- Signature: (self, rate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._getRate

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._invalidateCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ratesRequester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.allPersonalLimitedDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.bestPersonalDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateExchange

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateGoldToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateResourceToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.commonServerDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.defaultRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.discountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.discountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.exchangeDiscountPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.getExchangeRateName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.isDiscountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.isPersonalDiscountConfigEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedDiscountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ExchangeRatesWithDiscountsProvider__clear", 
    "exchange", 
    "fini", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider"
  ]
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider._ExchangeRatesWithDiscountsProvider__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "amount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rateType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EXCHANGE_NAME", 
    "_getExchangeRateObject", 
    "_getRate", 
    "init", 
    "isPersonalDiscountConfigEnabled"
  ], 
  "bases": [
    "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
  ]
}

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts._getExchangeRateObject

- Kind: method
- Signature: (self, rate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts._getRate

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts.isPersonalDiscountConfigEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "bestPersonalDiscount", 
    "commonServerDiscountRate", 
    "discountInfo", 
    "discountRate", 
    "exchangeDiscountPercent", 
    "fini", 
    "init", 
    "isDiscountAvailable", 
    "unlimitedDiscountRate", 
    "unlimitedRateAfterMainDiscount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRate", 
    "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations"
  ]
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.bestPersonalDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.commonServerDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.discountInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.discountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.exchangeDiscountPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.isDiscountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.unlimitedDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider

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

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider", 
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

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider"
}

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider", 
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

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider"
}

### gui.game_control.exchange_rates_with_discounts.IItemsCache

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

### gui.game_control.exchange_rates_with_discounts.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

### gui.game_control.exchange_rates_with_discounts.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache", 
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

### gui.game_control.exchange_rates_with_discounts.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache", 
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

### gui.game_control.exchange_rates_with_discounts.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

### gui.game_control.exchange_rates_with_discounts.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache", 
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

### gui.game_control.exchange_rates_with_discounts.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache", 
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

### gui.game_control.exchange_rates_with_discounts.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.UNINITIALIZED_CACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EXCHANGE_NAME", 
    "_getExchangeRateObject", 
    "init", 
    "isPersonalDiscountConfigEnabled"
  ], 
  "bases": [
    "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
  ]
}

### gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts._getExchangeRateObject

- Kind: method
- Signature: (self, rate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts.isPersonalDiscountConfigEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._ExchangeRatesConfig"
  ]
}

### gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts._filterTokensWithSubStr

- Kind: function
- Signature: (tokensDict, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tokensDict", 
      "template"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts._logger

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

### gui.game_control.exchange_rates_with_discounts.g_clientUpdateManager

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

### gui.game_control.exchange_rates_with_discounts.getCurrentTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.getExchangeRate

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.exchange_rates_with_discounts.getRateNameFromCurrencies

- Kind: function
- Signature: (currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currencies"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/exchange/exchange_rates_helper.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.exchange_rates_with_discounts.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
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

- gui.game_control.exchange_rates_with_discounts.EventManager — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.EventManager.clear (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.EventManager — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.EventManager.register (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.EventManager — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.Event — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.Event.clear (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__createDiscounts (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__getDiscountTokens (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isAnyUnlimitedDiscountAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isPersonalDiscountTheBestDiscount (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isPersonalLimitedDiscountAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__onSettingsChanged (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__onTokensUpdate (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._exchangeRateUpdated (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._getExchangeRateObject (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._getRate (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._invalidateCache (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateExchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateGoldToExchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateResourceToExchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.fini (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.isDiscountAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.isPersonalDiscountConfigEnabled (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__personalLimitedDiscountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__personalLimitedDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._allDiscounts (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._commonServerDiscountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._config (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._exchangeRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ratesRequester (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.allPersonalLimitedDiscounts (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.bestPersonalDiscount (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.commonServerDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.defaultRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.discountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.discountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.exchangeDiscountPercent (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.getExchangeRateName (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedDiscountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts — INHERITS → skeletons.gui.game_control.IExchangeRateWithDiscounts (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider._ExchangeRatesWithDiscountsProvider__clear (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.fini (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onDisconnected (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onLobbyInited (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRate._asdict (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRate._make (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ExchangeRate._replace (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRate.goldRateValue (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ExchangeRate.resourceRateValue (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts._getExchangeRateObject (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts._getRate (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts.isPersonalDiscountConfigEnabled (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts — INHERITS → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.fini (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.isDiscountAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.bestPersonalDiscount (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.commonServerDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.discountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.discountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.exchangeDiscountPercent (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.unlimitedDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — INHERITS → skeletons.gui.game_control.IExchangeRate (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts — INHERITS → skeletons.gui.game_control.IExchangeRateWithDiscountsOperations (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.IItemsCache — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IItemsCache — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IItemsCache.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IItemsCache — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IItemsCache — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.IItemsCache.update (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IItemsCache — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IItemsCache — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IItemsCache.items (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IItemsCache — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — DECLARES_PROPERTY → gui.game_control.exchange_rates_with_discounts.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts._getExchangeRateObject (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts.isPersonalDiscountConfigEnabled (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts — INHERITS → gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig.asDict (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig — DECLARES_METHOD → gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig.replace (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig — INHERITS → helpers.server_settings._ExchangeRatesConfig (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.exchange_rates_with_discounts — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.exchange_rates_with_discounts — IMPORTS → exchange.personal_discounts_helper (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts — IMPORTS → exchange.personal_discounts_parser (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:28Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 138 relationships.
