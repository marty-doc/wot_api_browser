# account_helpers.offers.sync_data runtime API

- Module: account_helpers.offers.sync_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:07Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### account_helpers.offers.sync_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseSyncDataCache", 
    "OffersSyncData", 
    "absolute_import", 
    "synchronizeDicts"
  ]
}

### account_helpers.offers.sync_data.BaseSyncDataCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_itemsStorage", 
    "_onGetCacheResponse", 
    "_onGetItemsResponse", 
    "_synchronize", 
    "getCache", 
    "getItems", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.sync_data.BaseSyncDataCache._itemsStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache._onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache._onGetItemsResponse

- Kind: method
- Signature: (self, itemsType, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache._synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache.getItems

- Kind: method
- Signature: (self, itemsType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.BaseSyncDataCache.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

### account_helpers.offers.sync_data.OffersSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_synchronize"
  ], 
  "bases": [
    "account_helpers.AccountSyncData.BaseSyncDataCache"
  ]
}

### account_helpers.offers.sync_data.OffersSyncData._synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.OffersSyncData"
}

### account_helpers.offers.sync_data.synchronizeDicts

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

- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache._onGetCacheResponse (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache._onGetItemsResponse (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache._synchronize (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache.getCache (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache.getItems (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache.setAccount (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_METHOD → account_helpers.offers.sync_data.BaseSyncDataCache.synchronize (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache — DECLARES_PROPERTY → account_helpers.offers.sync_data.BaseSyncDataCache._itemsStorage (Runtime property descriptor)
- account_helpers.offers.sync_data.BaseSyncDataCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.sync_data.OffersSyncData — DECLARES_METHOD → account_helpers.offers.sync_data.OffersSyncData._synchronize (Runtime class dictionary)
- account_helpers.offers.sync_data.OffersSyncData — INHERITS → account_helpers.AccountSyncData.BaseSyncDataCache (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:07Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
