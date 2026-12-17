# account_helpers.client_epic_meta_game runtime API

- Module: account_helpers.client_epic_meta_game
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:09Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### account_helpers.client_epic_meta_game

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AccountCommands", 
    "ClientEpicMetaGame", 
    "LOG_DEBUG_DEV", 
    "absolute_import", 
    "partial", 
    "skipResponse", 
    "synchronizeDicts"
  ]
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ClientEpicMetaGame__DATA_KEY", 
    "_ClientEpicMetaGame__onGetCacheResponse", 
    "_ClientEpicMetaGame__onGetResponse", 
    "becomeNonPlayerState", 
    "get", 
    "getCache", 
    "getStoredDiscount", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetResponse

- Kind: method
- Signature: (self, itemName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemName", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.becomeNonPlayerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.get

- Kind: method
- Signature: (self, itemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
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
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.getStoredDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.LOG_DEBUG_DEV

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

### account_helpers.client_epic_meta_game.partial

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

### account_helpers.client_epic_meta_game.skipResponse

- Kind: function
- Signature: (resultID, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resultID", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_epic_meta_game.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_epic_meta_game.synchronizeDicts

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

- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetResponse (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.get (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.getCache (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.getStoredDiscount (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.setAccount (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.synchronize (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_PROPERTY → account_helpers.client_epic_meta_game.ClientEpicMetaGame.becomeNonPlayerState (Runtime property descriptor)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_epic_meta_game.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_epic_meta_game — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:09Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 13 relationships.
