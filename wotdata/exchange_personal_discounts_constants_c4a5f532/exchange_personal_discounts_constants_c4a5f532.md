# exchange.personal_discounts_constants runtime API

- Module: exchange.personal_discounts_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:38Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### exchange.personal_discounts_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DIGITAL_TEMPLATE", 
    "EXCHANGE_NAME_TO_GAME_PARAM_NAME", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EXCHANGE_RATE_TYPES", 
    "Enum", 
    "ExchangeDiscountInfo", 
    "ExchangeDiscountType", 
    "ExchangeRate", 
    "ExchangeRateCoefficientType", 
    "ExchangeRateDiscountToken", 
    "ExchangeRateShowFormat", 
    "MAX_DISCOUNT_COEFFICIENT", 
    "MAX_DISCOUNT_VALUE", 
    "MAX_TIMESTAMP_VALUE", 
    "absolute_import", 
    "namedtuple"
  ]
}

### exchange.personal_discounts_constants.DIGITAL_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_constants.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_constants.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### exchange.personal_discounts_constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### exchange.personal_discounts_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_constants.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo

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

### exchange.personal_discounts_constants.ExchangeDiscountInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo", 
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

### exchange.personal_discounts_constants.ExchangeDiscountInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeDiscountInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo", 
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

### exchange.personal_discounts_constants.ExchangeDiscountInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeDiscountInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo", 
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

### exchange.personal_discounts_constants.ExchangeDiscountInfo.amountOfDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.discountLifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.discountType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.exchangeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.showFormat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountInfo.tokenName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeDiscountInfo"
}

### exchange.personal_discounts_constants.ExchangeDiscountType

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

### exchange.personal_discounts_constants.ExchangeRate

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

### exchange.personal_discounts_constants.ExchangeRate._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate", 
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

### exchange.personal_discounts_constants.ExchangeRate._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeRate object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate", 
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

### exchange.personal_discounts_constants.ExchangeRate._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeRate object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate", 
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

### exchange.personal_discounts_constants.ExchangeRate.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate"
}

### exchange.personal_discounts_constants.ExchangeRate.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "exchange.personal_discounts_constants.ExchangeRate"
}

### exchange.personal_discounts_constants.ExchangeRateCoefficientType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### exchange.personal_discounts_constants.ExchangeRateDiscountToken

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### exchange.personal_discounts_constants.ExchangeRateShowFormat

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

### exchange.personal_discounts_constants.MAX_DISCOUNT_COEFFICIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### exchange.personal_discounts_constants.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- exchange.personal_discounts_constants.Enum — DECLARES_METHOD → exchange.personal_discounts_constants.Enum._convert (Runtime class dictionary)
- exchange.personal_discounts_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_constants.ExchangeDiscountInfo._asdict (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_constants.ExchangeDiscountInfo._make (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_METHOD → exchange.personal_discounts_constants.ExchangeDiscountInfo._replace (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.amountOfDiscount (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.discountLifetime (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.discountType (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.exchangeType (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.isPersonal (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.showFormat (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeDiscountInfo.tokenName (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeDiscountInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeDiscountType — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeRateCoefficientType — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeRateDiscountToken — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeRateShowFormat — INHERITS → enum.Enum (Runtime class __bases__)
- exchange.personal_discounts_constants.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_constants.ExchangeRate._asdict (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_constants.ExchangeRate._make (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeRate — DECLARES_METHOD → exchange.personal_discounts_constants.ExchangeRate._replace (Runtime class dictionary)
- exchange.personal_discounts_constants.ExchangeRate — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeRate.goldRateValue (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeRate — DECLARES_PROPERTY → exchange.personal_discounts_constants.ExchangeRate.resourceRateValue (Runtime property descriptor)
- exchange.personal_discounts_constants.ExchangeRate — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:38Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 25 relationships.
