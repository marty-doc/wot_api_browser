# trade_in_common.constants_types runtime API

- Module: trade_in_common.constants_types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:56Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### trade_in_common.constants_types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "ConversionRule", 
    "TradeInInfo", 
    "absolute_import", 
    "namedtuple"
  ]
}

### trade_in_common.constants_types.CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### trade_in_common.constants_types.ConversionRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ConversionRule(freeExchange, sellPriceFactor, accessToken, checkVehicleAscendingLevels, visibleToEveryone, allowToBuyNotInShopVehicles)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accessToken", 
    "allowToBuyNotInShopVehicles", 
    "checkVehicleAscendingLevels", 
    "freeExchange", 
    "sellPriceFactor", 
    "visibleToEveryone"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### trade_in_common.constants_types.ConversionRule._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ConversionRule object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ConversionRule object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.accessToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.allowToBuyNotInShopVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.checkVehicleAscendingLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.freeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.sellPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.ConversionRule.visibleToEveryone

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.ConversionRule"
}

### trade_in_common.constants_types.TradeInInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TradeInInfo(sellGroupId, buyGroupId, conversionRule)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "buyGroupId", 
    "conversionRule", 
    "sellGroupId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### trade_in_common.constants_types.TradeInInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TradeInInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TradeInInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo.buyGroupId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo.conversionRule

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.TradeInInfo.sellGroupId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "trade_in_common.constants_types.TradeInInfo"
}

### trade_in_common.constants_types.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- trade_in_common.constants_types.ConversionRule — DECLARES_METHOD → trade_in_common.constants_types.ConversionRule._asdict (Runtime class dictionary)
- trade_in_common.constants_types.ConversionRule — DECLARES_METHOD → trade_in_common.constants_types.ConversionRule._make (Runtime class dictionary)
- trade_in_common.constants_types.ConversionRule — DECLARES_METHOD → trade_in_common.constants_types.ConversionRule._replace (Runtime class dictionary)
- trade_in_common.constants_types.ConversionRule — DECLARES_PROPERTY → trade_in_common.constants_types.ConversionRule.accessToken (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule — DECLARES_PROPERTY → trade_in_common.constants_types.ConversionRule.allowToBuyNotInShopVehicles (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule — DECLARES_PROPERTY → trade_in_common.constants_types.ConversionRule.checkVehicleAscendingLevels (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule — DECLARES_PROPERTY → trade_in_common.constants_types.ConversionRule.freeExchange (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule — DECLARES_PROPERTY → trade_in_common.constants_types.ConversionRule.sellPriceFactor (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule — DECLARES_PROPERTY → trade_in_common.constants_types.ConversionRule.visibleToEveryone (Runtime property descriptor)
- trade_in_common.constants_types.ConversionRule — INHERITS → __builtin__.tuple (Runtime class __bases__)
- trade_in_common.constants_types.TradeInInfo — DECLARES_METHOD → trade_in_common.constants_types.TradeInInfo._asdict (Runtime class dictionary)
- trade_in_common.constants_types.TradeInInfo — DECLARES_METHOD → trade_in_common.constants_types.TradeInInfo._make (Runtime class dictionary)
- trade_in_common.constants_types.TradeInInfo — DECLARES_METHOD → trade_in_common.constants_types.TradeInInfo._replace (Runtime class dictionary)
- trade_in_common.constants_types.TradeInInfo — DECLARES_PROPERTY → trade_in_common.constants_types.TradeInInfo.buyGroupId (Runtime property descriptor)
- trade_in_common.constants_types.TradeInInfo — DECLARES_PROPERTY → trade_in_common.constants_types.TradeInInfo.conversionRule (Runtime property descriptor)
- trade_in_common.constants_types.TradeInInfo — DECLARES_PROPERTY → trade_in_common.constants_types.TradeInInfo.sellGroupId (Runtime property descriptor)
- trade_in_common.constants_types.TradeInInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:56Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 17 relationships.
