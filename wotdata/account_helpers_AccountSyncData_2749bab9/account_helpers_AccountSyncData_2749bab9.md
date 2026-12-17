# account_helpers.AccountSyncData runtime API

- Module: account_helpers.AccountSyncData
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:07Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### account_helpers.AccountSyncData

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "AccountSyncData", 
    "BaseSyncDataCache", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SimpleCache", 
    "SyncController", 
    "absolute_import", 
    "accountDataExtractPersistent", 
    "accountDataGetDiffForPersistent", 
    "accountDataMergePersistent", 
    "accountDataPersistentHash", 
    "isFullSyncDiff", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.AccountSyncData.AccountSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AccountSyncData__clearPersistentCache", 
    "_AccountSyncData__getNextSyncID", 
    "_AccountSyncData__notifySubscribers", 
    "_AccountSyncData__onSyncComplete", 
    "_AccountSyncData__onSyncResponse", 
    "_AccountSyncData__savePersistentCache", 
    "_AccountSyncData__sendSyncRequest", 
    "_resynchronize", 
    "_synchronize", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "updatePersistentCache", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__clearPersistentCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__getNextSyncID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__notifySubscribers

- Kind: method
- Signature: (self, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__onSyncComplete

- Kind: method
- Signature: (self, syncID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "resultID", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__savePersistentCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__sendSyncRequest

- Kind: method
- Signature: (self, rqID, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqID", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData._resynchronize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData._synchronize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData.updatePersistentCache

- Kind: method
- Signature: (self, ext, isFullSync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ext", 
      "isFullSync"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.AccountSyncData.waitForSync

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.BaseSyncDataCache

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

### account_helpers.AccountSyncData.BaseSyncDataCache._itemsStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

### account_helpers.AccountSyncData.BaseSyncDataCache._onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.BaseSyncDataCache._onGetItemsResponse

- Kind: method
- Signature: (self, itemsType, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.BaseSyncDataCache._synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.BaseSyncDataCache.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.BaseSyncDataCache.getItems

- Kind: method
- Signature: (self, itemsType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.BaseSyncDataCache.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.BaseSyncDataCache.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.BaseSyncDataCache.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.BaseSyncDataCache.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache", 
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

### account_helpers.AccountSyncData.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.AccountSyncData.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.AccountSyncData.SimpleCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SimpleCache__load", 
    "clear", 
    "get", 
    "getAccount", 
    "getData", 
    "getDescr", 
    "getFileName", 
    "save", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.AccountSyncData.SimpleCache._SimpleCache__load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SimpleCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SimpleCache.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SimpleCache.getAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SimpleCache.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SimpleCache.getDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SimpleCache.getFileName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SimpleCache.save

- Kind: method
- Signature: (self, descr, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descr", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SimpleCache.setAccount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SyncController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SyncController__STREAM_ERRORS_LIMIT", 
    "_SyncController__onSyncResponse", 
    "_SyncController__onSyncStreamComplete", 
    "destroy", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.AccountSyncData.SyncController._SyncController__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SyncController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "syncID", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SyncController._SyncController__onSyncStreamComplete

- Kind: method
- Signature: (self, syncID, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SyncController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SyncController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SyncController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.SyncController.request

- Kind: method
- Signature: (self, syncID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.AccountSyncData.SyncController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.accountDataExtractPersistent

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.accountDataGetDiffForPersistent

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc_accountdata.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.accountDataMergePersistent

- Kind: function
- Signature: (data, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "cache"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.accountDataPersistentHash

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.isFullSyncDiff

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.AccountSyncData.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.AccountSyncData.synchronizeDicts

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

- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__clearPersistentCache (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__getNextSyncID (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__notifySubscribers (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__onSyncComplete (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__onSyncResponse (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__savePersistentCache (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__sendSyncRequest (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._resynchronize (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData._synchronize (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData.setAccount (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData.updatePersistentCache (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — DECLARES_METHOD → account_helpers.AccountSyncData.AccountSyncData.waitForSync (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache._onGetCacheResponse (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache._onGetItemsResponse (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache._synchronize (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache.getCache (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache.getItems (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache.setAccount (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_METHOD → account_helpers.AccountSyncData.BaseSyncDataCache.synchronize (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache — DECLARES_PROPERTY → account_helpers.AccountSyncData.BaseSyncDataCache._itemsStorage (Runtime property descriptor)
- account_helpers.AccountSyncData.BaseSyncDataCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache._SimpleCache__load (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache.clear (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache.get (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache.getAccount (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache.getData (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache.getDescr (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache.getFileName (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache.save (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — DECLARES_METHOD → account_helpers.AccountSyncData.SimpleCache.setAccount (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.SyncController — DECLARES_METHOD → account_helpers.AccountSyncData.SyncController._SyncController__onSyncResponse (Runtime class dictionary)
- account_helpers.AccountSyncData.SyncController — DECLARES_METHOD → account_helpers.AccountSyncData.SyncController._SyncController__onSyncStreamComplete (Runtime class dictionary)
- account_helpers.AccountSyncData.SyncController — DECLARES_METHOD → account_helpers.AccountSyncData.SyncController.destroy (Runtime class dictionary)
- account_helpers.AccountSyncData.SyncController — DECLARES_METHOD → account_helpers.AccountSyncData.SyncController.request (Runtime class dictionary)
- account_helpers.AccountSyncData.SyncController — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:07Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 43 relationships.
