# account_helpers.offers.sync_data runtime API

- Module: account_helpers.offers.sync_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:17Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### account_helpers.offers.sync_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 10, 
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
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.BaseSyncDataCache._onGetItemsResponse

- Kind: method
- Signature: (self, itemsType, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemsType", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.BaseSyncDataCache._synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.BaseSyncDataCache.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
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
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.BaseSyncDataCache.getItems

- Kind: method
- Signature: (self, itemsType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemsType", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.BaseSyncDataCache.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.BaseSyncDataCache.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.OffersSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "account_helpers.offers.sync_data.OffersSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/sync_data.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.sync_data.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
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

- 2026-12-17T11:46:17Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
