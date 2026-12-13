# exchange.personal_discounts_helper runtime API

- Module: exchange.personal_discounts_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:13Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### exchange.personal_discounts_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ExchangeDiscountInfo", 
    "ExchangeDiscountType", 
    "ExchangeRate", 
    "ExchangeRateShowFormat", 
    "_logger", 
    "absolute_import", 
    "calculateGoldExchange", 
    "calculateGoldExchangeWithDiscounts", 
    "calculateRequiredGoldFromSelectedResource", 
    "calculateResourceExchangeWithDiscounts", 
    "createCommonDiscount", 
    "division", 
    "getDiscountsRequiredForExchange", 
    "getPersonalDiscountsAndCommonDiscount", 
    "isExchangeRateDiscountAvailable", 
    "logging", 
    "math", 
    "sortExchangeRatesDiscounts", 
    "sortExchangeRatesDiscountsKey", 
    "typing"
  ]
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo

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

### exchange.personal_discounts_helper.ExchangeDiscountInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeDiscountInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeDiscountInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.amountOfDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.discountLifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.discountType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.exchangeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.showFormat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountInfo.tokenName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeDiscountInfo"
}

### exchange.personal_discounts_helper.ExchangeDiscountType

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

### exchange.personal_discounts_helper.ExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExchangeRate(goldRateValue, resourceRateValue)

Attributes JSON:
{
  "attribute_count": 14, 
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

### exchange.personal_discounts_helper.ExchangeRate._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRate._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeRate object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRate._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeRate object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRate.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRate.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_helper.ExchangeRate"
}

### exchange.personal_discounts_helper.ExchangeRateShowFormat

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

### exchange.personal_discounts_helper._logger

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

### exchange.personal_discounts_helper.calculateGoldExchange

- Kind: function
- Signature: (discount, goldExchangeAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.calculateGoldExchangeWithDiscounts

- Kind: function
- Signature: (discounts, goldExchangeAmount, defaultRate, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.calculateRequiredGoldFromSelectedResource

- Kind: function
- Signature: (discount, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.calculateResourceExchangeWithDiscounts

- Kind: function
- Signature: (discounts, resourceAmount, defaultRate, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.createCommonDiscount

- Kind: function
- Signature: (exchangeType, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.getDiscountsRequiredForExchange

- Kind: function
- Signature: (discounts, goldExchangeAmount, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.getPersonalDiscountsAndCommonDiscount

- Kind: function
- Signature: (discounts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.isExchangeRateDiscountAvailable

- Kind: function
- Signature: (discount, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.sortExchangeRatesDiscounts

- Kind: function
- Signature: (discountsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### exchange.personal_discounts_helper.sortExchangeRatesDiscountsKey

- Kind: function
- Signature: (discount)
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

- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_helper.ExchangeDiscountInfo._asdict (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_helper.ExchangeDiscountInfo._make (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_helper.ExchangeDiscountInfo._replace (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.amountOfDiscount (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.discountLifetime (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.discountType (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.exchangeType (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.isPersonal (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.showFormat (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeDiscountInfo.tokenName (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeDiscountInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_helper.ExchangeDiscountType — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_helper.ExchangeRateShowFormat — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_helper.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_helper.ExchangeRate._asdict (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_helper.ExchangeRate._make (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_helper.ExchangeRate._replace (Runtime class dictionary)
- exchange.personal_discounts_helper.ExchangeRate — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeRate.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeRate — DECLARES_PROPERTY → exchange.personal_discounts_helper.ExchangeRate.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_helper.ExchangeRate — INHERITS → __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- exchange.personal_discounts_helper — IMPORTS → logging (Runtime module namespace reference)
- exchange.personal_discounts_helper — IMPORTS → math (Runtime module namespace reference)
- exchange.personal_discounts_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:26Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 25 relationships.
