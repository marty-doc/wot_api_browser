# account_helpers.client_badges runtime API

- Module: account_helpers.client_badges
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:08Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### account_helpers.client_badges

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AccountCommands", 
    "ClientBadges", 
    "_logger", 
    "_skipResponse", 
    "absolute_import", 
    "logging", 
    "partial"
  ]
}

### account_helpers.client_badges.ClientBadges

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ClientBadges__onGetCacheResponse", 
    "_ClientBadges__onGetResponse", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "selectBadges", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.client_badges.ClientBadges._ClientBadges__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.ClientBadges._ClientBadges__onGetResponse

- Kind: method
- Signature: (self, item, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.ClientBadges.get

- Kind: method
- Signature: (self, item, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.ClientBadges.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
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
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.ClientBadges.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.ClientBadges.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.ClientBadges.selectBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "badgeList", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.ClientBadges.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.ClientBadges.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_badges.ClientBadges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges._logger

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

### account_helpers.client_badges._skipResponse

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
    "filename": "scripts/client/account_helpers/client_badges.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.client_badges.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges._ClientBadges__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges._ClientBadges__onGetResponse (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges.get (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges.getCache (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges.selectBadges (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges.setAccount (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — DECLARES_METHOD → account_helpers.client_badges.ClientBadges.synchronize (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_badges.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_badges — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.client_badges — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.client_badges — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:08Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
