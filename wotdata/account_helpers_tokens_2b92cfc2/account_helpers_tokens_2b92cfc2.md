# account_helpers.tokens runtime API

- Module: account_helpers.tokens
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:30Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### account_helpers.tokens

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AccountCommands", 
    "Tokens", 
    "_getProxy", 
    "absolute_import", 
    "deprecated", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.tokens.Tokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Tokens__onGetCacheResponse", 
    "acceptBoxRerollRewards", 
    "getCache", 
    "getInfoLootBox", 
    "getToken", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "openLootBox", 
    "rerollBox", 
    "resetLootBoxStatistics", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.tokens.Tokens._Tokens__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.acceptBoxRerollRewards

- Kind: method
- Signature: (self, boxID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "boxID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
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
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.getInfoLootBox

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81951, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.tokens.Tokens.getToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.openLootBox

- Kind: method
- Signature: (self, boxID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "boxID", 
      "count", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.rerollBox

- Kind: method
- Signature: (self, boxID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "boxID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.resetLootBoxStatistics

- Kind: method
- Signature: (self, boxIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "boxIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.Tokens.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens._getProxy

- Kind: function
- Signature: (callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/tokens.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.deprecated

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.tokens.partial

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

### account_helpers.tokens.synchronizeDicts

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

- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens._Tokens__onGetCacheResponse (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.acceptBoxRerollRewards (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.getCache (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.getInfoLootBox (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.getToken (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.openLootBox (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.rerollBox (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.resetLootBoxStatistics (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.setAccount (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.synchronize (Runtime class dictionary)
- account_helpers.tokens.Tokens — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.tokens.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.tokens — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:30Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.
