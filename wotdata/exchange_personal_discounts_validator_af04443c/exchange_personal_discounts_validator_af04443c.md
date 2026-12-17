# exchange.personal_discounts_validator runtime API

- Module: exchange.personal_discounts_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:39Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### exchange.personal_discounts_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseExchangeValidator", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "ExchangeDiscountInfo", 
    "ExchangeDiscountType", 
    "ExchangeRate", 
    "ExchangeRateShowFormat", 
    "GoldExchangeValidator", 
    "MAX_DISCOUNT_COEFFICIENT", 
    "MAX_DISCOUNT_VALUE", 
    "MAX_TIMESTAMP_VALUE", 
    "XpExchangeValidator", 
    "absolute_import", 
    "division", 
    "isDiscountValuesCorrect"
  ]
}

### exchange.personal_discounts_validator.BaseExchangeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_isDiscountAmountCorrect", 
    "_isDynamicCoefficientCorrect", 
    "_isStaticCoefficientCorrect", 
    "_isUnLimited", 
    "_maxDiscountValue", 
    "_maxLifetime", 
    "_maxRateMultiplier", 
    "_minDiscountRate", 
    "defaultDynamicCoefficient", 
    "defaultStaticCoefficient", 
    "dynamicCoefficient", 
    "isValid", 
    "isValidDiscountAmount", 
    "isValidDiscountLifetime", 
    "isValidDiscountRates", 
    "isValidShowFormat", 
    "maxDiscountVal", 
    "staticCoefficient"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### exchange.personal_discounts_validator.BaseExchangeValidator._isDiscountAmountCorrect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator._isDynamicCoefficientCorrect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator._isStaticCoefficientCorrect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator._isUnLimited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.defaultDynamicCoefficient

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.defaultStaticCoefficient

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.dynamicCoefficient

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/exchange/personal_discounts_validator.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### exchange.personal_discounts_validator.BaseExchangeValidator.isValidDiscountAmount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.isValidDiscountLifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.isValidDiscountRates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.isValidShowFormat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.maxDiscountVal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.BaseExchangeValidator.staticCoefficient

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.BaseExchangeValidator"
}

### exchange.personal_discounts_validator.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExchangeDiscountInfo(isPersonal, exchangeType, discountType, goldRateValue, resourceRateValue, showFormat, amountOfDiscount, discountLifetime, tokenName)

Attributes JSON:
{
  "attribute_count": 13, 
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

### exchange.personal_discounts_validator.ExchangeDiscountInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo", 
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

### exchange.personal_discounts_validator.ExchangeDiscountInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeDiscountInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo", 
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

### exchange.personal_discounts_validator.ExchangeDiscountInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeDiscountInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo", 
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

### exchange.personal_discounts_validator.ExchangeDiscountInfo.amountOfDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo.discountLifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo.discountType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo.exchangeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo.showFormat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountInfo.tokenName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeDiscountInfo"
}

### exchange.personal_discounts_validator.ExchangeDiscountType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### exchange.personal_discounts_validator.ExchangeRate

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

### exchange.personal_discounts_validator.ExchangeRate._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_validator.ExchangeRate", 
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

### exchange.personal_discounts_validator.ExchangeRate._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeRate object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_validator.ExchangeRate", 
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

### exchange.personal_discounts_validator.ExchangeRate._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeRate object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_validator.ExchangeRate", 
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

### exchange.personal_discounts_validator.ExchangeRate.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeRate"
}

### exchange.personal_discounts_validator.ExchangeRate.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_validator.ExchangeRate"
}

### exchange.personal_discounts_validator.ExchangeRateShowFormat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### exchange.personal_discounts_validator.GoldExchangeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_minDiscountRate"
  ], 
  "bases": [
    "exchange.personal_discounts_validator.BaseExchangeValidator"
  ]
}

### exchange.personal_discounts_validator.MAX_DISCOUNT_COEFFICIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### exchange.personal_discounts_validator.XpExchangeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_minDiscountRate"
  ], 
  "bases": [
    "exchange.personal_discounts_validator.BaseExchangeValidator"
  ]
}

### exchange.personal_discounts_validator.isDiscountValuesCorrect

- Kind: function
- Signature: (discount, defaultGoldRateValue, defaultResourceRateValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "discount", 
      "defaultGoldRateValue", 
      "defaultResourceRateValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/exchange/personal_discounts_validator.py", 
    "first_line": 10, 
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

- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_METHOD → exchange.personal_discounts_validator.BaseExchangeValidator.isValid (Runtime class dictionary)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator._isDiscountAmountCorrect (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator._isDynamicCoefficientCorrect (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator._isStaticCoefficientCorrect (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator._isUnLimited (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.defaultDynamicCoefficient (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.defaultStaticCoefficient (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.dynamicCoefficient (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.isValidDiscountAmount (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.isValidDiscountLifetime (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.isValidDiscountRates (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.isValidShowFormat (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.maxDiscountVal (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — DECLARES_PROPERTY → exchange.personal_discounts_validator.BaseExchangeValidator.staticCoefficient (Runtime property descriptor)
- exchange.personal_discounts_validator.BaseExchangeValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_validator.ExchangeDiscountInfo._asdict (Runtime class dictionary)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_validator.ExchangeDiscountInfo._make (Runtime class dictionary)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_validator.ExchangeDiscountInfo._replace (Runtime class dictionary)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.amountOfDiscount (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.discountLifetime (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.discountType (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.exchangeType (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.isPersonal (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.showFormat (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeDiscountInfo.tokenName (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeDiscountInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_validator.ExchangeDiscountType — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_validator.ExchangeRateShowFormat — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_validator.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_validator.ExchangeRate._asdict (Runtime class dictionary)
- exchange.personal_discounts_validator.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_validator.ExchangeRate._make (Runtime class dictionary)
- exchange.personal_discounts_validator.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_validator.ExchangeRate._replace (Runtime class dictionary)
- exchange.personal_discounts_validator.ExchangeRate — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeRate.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeRate — DECLARES_PROPERTY → exchange.personal_discounts_validator.ExchangeRate.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_validator.ExchangeRate — INHERITS → __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_validator.GoldExchangeValidator — INHERITS → exchange.personal_discounts_validator.BaseExchangeValidator (Runtime class __bases__)
- exchange.personal_discounts_validator.XpExchangeValidator — INHERITS → exchange.personal_discounts_validator.BaseExchangeValidator (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:39Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 38 relationships.
