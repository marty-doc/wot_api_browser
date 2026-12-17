# account_helpers.client_recycle_bin runtime API

- Module: account_helpers.client_recycle_bin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:09Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### account_helpers.client_recycle_bin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AccountCommands", 
    "ClientRecycleBin", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.client_recycle_bin.ClientRecycleBin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ClientRecycleBin__onGetCacheResponse", 
    "_ClientRecycleBin__onGetItemsResponse", 
    "getCache", 
    "getItems", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "restoreTankman", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.client_recycle_bin.ClientRecycleBin._ClientRecycleBin__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.ClientRecycleBin._ClientRecycleBin__onGetItemsResponse

- Kind: method
- Signature: (self, itemsType, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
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
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.ClientRecycleBin.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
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
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.ClientRecycleBin.getItems

- Kind: method
- Signature: (self, itemsType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemsType", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.ClientRecycleBin.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.ClientRecycleBin.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.ClientRecycleBin.restoreTankman

- Kind: method
- Signature: (self, tmanInvID, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "groupID", 
      "groupSize", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.ClientRecycleBin.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.ClientRecycleBin.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_recycle_bin.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_recycle_bin.partial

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

### account_helpers.client_recycle_bin.synchronizeDicts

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

- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin._ClientRecycleBin__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin._ClientRecycleBin__onGetItemsResponse (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin.getCache (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin.getItems (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin.restoreTankman (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin.setAccount (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — DECLARES_METHOD → account_helpers.client_recycle_bin.ClientRecycleBin.synchronize (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_recycle_bin.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_recycle_bin — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:09Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
