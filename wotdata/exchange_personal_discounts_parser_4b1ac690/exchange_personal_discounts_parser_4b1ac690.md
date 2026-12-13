# exchange.personal_discounts_parser runtime API

- Module: exchange.personal_discounts_parser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:27Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### exchange.personal_discounts_parser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "DIGITAL_TEMPLATE", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "ExchangeDiscountInfo", 
    "ExchangeDiscountType", 
    "ExchangeRateCoefficientType", 
    "ExchangeRateDiscountToken", 
    "ExchangeRateShowFormat", 
    "_calculateDiscountRate", 
    "_createDiscountInfoFromDict", 
    "_getDiscountFromTokensInfo", 
    "_logger", 
    "_parseToken", 
    "_updateDiscountLimit", 
    "absolute_import", 
    "convertTokensToExchangeDiscounts", 
    "decimal_round", 
    "isDiscountValuesCorrect", 
    "isExchangeRateDiscountAvailable", 
    "logging", 
    "lru_cache", 
    "re", 
    "typing"
  ]
}

### exchange.personal_discounts_parser.DIGITAL_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_parser.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_parser.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExchangeDiscountInfo(isPersonal, exchangeType, discountType, goldRateValue, resourceRateValue, showFormat, amountOfDiscount, discountLifetime, tokenName)

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amountOfDiscount", 
    "discountLifetime", 
    "discountType", 
    "exchangeType", 
    "goldRateValue", 
    "isPersonal", 
    "resourceRateValue", 
    "showFormat", 
    "tokenName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeDiscountInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeDiscountInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.amountOfDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.discountLifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.discountType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.exchangeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.showFormat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountInfo.tokenName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_parser.ExchangeDiscountInfo"
}

### exchange.personal_discounts_parser.ExchangeDiscountType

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

### exchange.personal_discounts_parser.ExchangeRateCoefficientType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AMOUNT", 
    "MULTIPLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### exchange.personal_discounts_parser.ExchangeRateDiscountToken

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LIMIT_TYPE", 
    "RATE_TYPE", 
    "RATE_VALUE", 
    "SHOW_FORMAT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### exchange.personal_discounts_parser.ExchangeRateShowFormat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "COEFFICIENT", 
    "INTEGER", 
    "LIMITED", 
    "TEMPORARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### exchange.personal_discounts_parser._calculateDiscountRate

- Kind: function
- Signature: (parsedToken, defaultGoldRateValue, defaultResourceRateValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser._createDiscountInfoFromDict

- Kind: function
- Signature: (tokenInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser._getDiscountFromTokensInfo

- Kind: function
- Signature: (tokenName, tokenInfo, defaultGoldRateValue, defaultResourceRateValue, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### exchange.personal_discounts_parser._parseToken

- Kind: function
- Signature: (tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser._updateDiscountLimit

- Kind: function
- Signature: (tokenInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser.convertTokensToExchangeDiscounts

- Kind: function
- Signature: (tokens, defCourse, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser.isDiscountValuesCorrect

- Kind: function
- Signature: (discount, defaultGoldRateValue, defaultResourceRateValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser.isExchangeRateDiscountAvailable

- Kind: function
- Signature: (discount, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_parser.lru_cache

- Kind: function
- Signature: (maxsize=100, typed=False)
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

- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_parser.ExchangeDiscountInfo._asdict (Runtime class dictionary)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_parser.ExchangeDiscountInfo._make (Runtime class dictionary)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_parser.ExchangeDiscountInfo._replace (Runtime class dictionary)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.amountOfDiscount (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.discountLifetime (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.discountType (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.exchangeType (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.isPersonal (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.showFormat (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_parser.ExchangeDiscountInfo.tokenName (Runtime property descriptor)
- exchange.personal_discounts_parser.ExchangeDiscountInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_parser.ExchangeDiscountType — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_parser.ExchangeRateCoefficientType — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_parser.ExchangeRateDiscountToken — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_parser.ExchangeRateShowFormat — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_parser — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- exchange.personal_discounts_parser — IMPORTS → logging (Runtime module namespace reference)
- exchange.personal_discounts_parser — IMPORTS → re (Runtime module namespace reference)
- exchange.personal_discounts_parser — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:27Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 21 relationships.
