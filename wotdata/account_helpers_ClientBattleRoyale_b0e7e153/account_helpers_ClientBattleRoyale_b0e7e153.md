# account_helpers.ClientBattleRoyale runtime API

- Module: account_helpers.ClientBattleRoyale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:10Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### account_helpers.ClientBattleRoyale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AccountCommands", 
    "ClientBattleRoyale", 
    "LOG_DEBUG_DEV", 
    "_skipResponse", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ClientBattleRoyale__DATA_KEY", 
    "_ClientBattleRoyale__onGetCacheResponse", 
    "_ClientBattleRoyale__onGetResponse", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetResponse

- Kind: method
- Signature: (self, itemName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale", 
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
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.get

- Kind: method
- Signature: (self, itemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale", 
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
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.LOG_DEBUG_DEV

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

### account_helpers.ClientBattleRoyale._skipResponse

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
    "filename": "scripts/client/account_helpers/ClientBattleRoyale.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientBattleRoyale.partial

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

### account_helpers.ClientBattleRoyale.synchronizeDicts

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

- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetCacheResponse (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetResponse (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.get (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.getCache (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.setAccount (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.synchronize (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.ClientBattleRoyale.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.ClientBattleRoyale — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:10Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.
