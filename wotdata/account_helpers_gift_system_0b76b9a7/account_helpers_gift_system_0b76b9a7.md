# account_helpers.gift_system runtime API

- Module: account_helpers.gift_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:06Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### account_helpers.gift_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountCommands", 
    "GiftSystem", 
    "GiftsHistoryData", 
    "_CACHE_DIFF_KEY", 
    "_GIFT_SYSTEM_KEY", 
    "_RequestHistoryProxy", 
    "_logger", 
    "_packEventHistoryData", 
    "absolute_import", 
    "logging", 
    "makeTupleByDict", 
    "partial", 
    "synchronizeDicts", 
    "typing"
  ]
}

### account_helpers.gift_system.GiftSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GiftSystem__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "requestGiftsHistory", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.gift_system.GiftSystem._GiftSystem__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

### account_helpers.gift_system.GiftSystem.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

### account_helpers.gift_system.GiftSystem.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

### account_helpers.gift_system.GiftSystem.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

### account_helpers.gift_system.GiftSystem.requestGiftsHistory

- Kind: method
- Signature: (self, reqEventIds, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

### account_helpers.gift_system.GiftSystem.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

### account_helpers.gift_system.GiftsHistoryData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GiftsHistoryData(aggregated, detailed)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aggregated", 
    "detailed"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### account_helpers.gift_system.GiftsHistoryData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

### account_helpers.gift_system.GiftsHistoryData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GiftsHistoryData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

### account_helpers.gift_system.GiftsHistoryData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GiftsHistoryData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

### account_helpers.gift_system.GiftsHistoryData.aggregated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

### account_helpers.gift_system.GiftsHistoryData.detailed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

### account_helpers.gift_system._CACHE_DIFF_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.gift_system._GIFT_SYSTEM_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.gift_system._RequestHistoryProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.gift_system._logger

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

### account_helpers.gift_system._packEventHistoryData

- Kind: function
- Signature: (eventExt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gift_system.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gift_system.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.gift_system.synchronizeDicts

- Kind: function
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

- account_helpers.gift_system.GiftSystem — DECLARES_METHOD → account_helpers.gift_system.GiftSystem._GiftSystem__onGetCacheResponse (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem — DECLARES_METHOD → account_helpers.gift_system.GiftSystem.getCache (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem — DECLARES_METHOD → account_helpers.gift_system.GiftSystem.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem — DECLARES_METHOD → account_helpers.gift_system.GiftSystem.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem — DECLARES_METHOD → account_helpers.gift_system.GiftSystem.requestGiftsHistory (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem — DECLARES_METHOD → account_helpers.gift_system.GiftSystem.synchronize (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.gift_system.GiftsHistoryData — DECLARES_METHOD → account_helpers.gift_system.GiftsHistoryData._asdict (Runtime class dictionary)
- account_helpers.gift_system.GiftsHistoryData — DECLARES_METHOD → account_helpers.gift_system.GiftsHistoryData._make (Runtime class dictionary)
- account_helpers.gift_system.GiftsHistoryData — DECLARES_METHOD → account_helpers.gift_system.GiftsHistoryData._replace (Runtime class dictionary)
- account_helpers.gift_system.GiftsHistoryData — DECLARES_PROPERTY → account_helpers.gift_system.GiftsHistoryData.aggregated (Runtime property descriptor)
- account_helpers.gift_system.GiftsHistoryData — DECLARES_PROPERTY → account_helpers.gift_system.GiftsHistoryData.detailed (Runtime property descriptor)
- account_helpers.gift_system.GiftsHistoryData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- account_helpers.gift_system._RequestHistoryProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.gift_system.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.gift_system — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.gift_system — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.gift_system — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.gift_system — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:06Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 19 relationships.
