# web.web_client_api.exchange runtime API

- Module: web.web_client_api.exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:13Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### web.web_client_api.exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "ExchangeDiscountType", 
    "Field", 
    "IExchangeRatesWithDiscountsProvider", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "W2CSchema", 
    "_CreditsSchema", 
    "_GoldSchema", 
    "_selectedAmountValidator", 
    "absolute_import", 
    "convertToGuiLimit", 
    "dependency", 
    "getShowFormatRate", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.exchange.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.exchange.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.exchange.ExchangeDiscountType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "LIMITED", 
    "UNLIMITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### web.web_client_api.exchange.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.exchange.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.Field"
}

### web.web_client_api.exchange.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.Field"
}

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider"
}

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider"
}

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider"
}

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider"
}

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EXCHNAGE_RATES_MAPPING", 
    "_PersonalExchangeRatesDiscountsWebApi__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict", 
    "calculateCreditsToGoldExchange", 
    "calculateGoldToCreditsExchange", 
    "getHandlers", 
    "getPersonalDiscounts", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Kind: method
- Signature: (discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

### web.web_client_api.exchange.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.exchange._CreditsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "credits_amount"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.exchange._GoldSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "gold_amount"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.exchange._selectedAmountValidator

- Kind: function
- Signature: (value, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.exchange.convertToGuiLimit

- Kind: function
- Signature: (discount, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.exchange.getShowFormatRate

- Kind: function
- Signature: (discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.exchange.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.exchange.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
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

- web.web_client_api.exchange.ExchangeDiscountType — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.exchange.Field — DECLARES_METHOD → web.web_client_api.exchange.Field.hasType (Runtime class dictionary)
- web.web_client_api.exchange.Field — DECLARES_METHOD → web.web_client_api.exchange.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.exchange.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.exchange.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.exchange._CreditsSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.exchange._GoldSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.exchange — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:13Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 19 relationships.
