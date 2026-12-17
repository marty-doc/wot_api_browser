# account_helpers.ClientGoodies runtime API

- Module: account_helpers.ClientGoodies
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:10Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### account_helpers.ClientGoodies

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AccountCommands", 
    "ClientGoodies", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.ClientGoodies.ClientGoodies

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ClientGoodies__onGetCacheResponse", 
    "_ClientGoodies__onGetItemsResponse", 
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

### account_helpers.ClientGoodies.ClientGoodies._ClientGoodies__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientGoodies.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientGoodies.ClientGoodies._ClientGoodies__onGetItemsResponse

- Kind: method
- Signature: (self, itemsType, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies", 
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
    "filename": "scripts/client/account_helpers/ClientGoodies.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientGoodies.ClientGoodies.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies", 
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
    "filename": "scripts/client/account_helpers/ClientGoodies.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientGoodies.ClientGoodies.getItems

- Kind: method
- Signature: (self, itemsType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemsType", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientGoodies.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientGoodies.ClientGoodies.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientGoodies.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientGoodies.ClientGoodies.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientGoodies.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientGoodies.ClientGoodies.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientGoodies.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientGoodies.ClientGoodies.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/ClientGoodies.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.ClientGoodies.partial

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

### account_helpers.ClientGoodies.synchronizeDicts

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

- account_helpers.ClientGoodies.ClientGoodies — DECLARES_METHOD → account_helpers.ClientGoodies.ClientGoodies._ClientGoodies__onGetCacheResponse (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies — DECLARES_METHOD → account_helpers.ClientGoodies.ClientGoodies._ClientGoodies__onGetItemsResponse (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies — DECLARES_METHOD → account_helpers.ClientGoodies.ClientGoodies.getCache (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies — DECLARES_METHOD → account_helpers.ClientGoodies.ClientGoodies.getItems (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies — DECLARES_METHOD → account_helpers.ClientGoodies.ClientGoodies.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies — DECLARES_METHOD → account_helpers.ClientGoodies.ClientGoodies.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies — DECLARES_METHOD → account_helpers.ClientGoodies.ClientGoodies.setAccount (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies — DECLARES_METHOD → account_helpers.ClientGoodies.ClientGoodies.synchronize (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.ClientGoodies.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.ClientGoodies — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:10Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
