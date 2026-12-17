# account_helpers.achievements20 runtime API

- Module: account_helpers.achievements20
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:07Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### account_helpers.achievements20

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AccountCommands", 
    "Achievements20", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts", 
    "typing"
  ]
}

### account_helpers.achievements20.Achievements20

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Achievements20__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setAchievementsLayout", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.achievements20.Achievements20._Achievements20__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.achievements20.Achievements20.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20", 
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
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.achievements20.Achievements20.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.achievements20.Achievements20.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.achievements20.Achievements20.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.achievements20.Achievements20.setAchievementsLayout

- Kind: method
- Signature: (self, layout, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layout", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.achievements20.Achievements20.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.achievements20.partial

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

### account_helpers.achievements20.synchronizeDicts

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

- account_helpers.achievements20.Achievements20 — DECLARES_METHOD → account_helpers.achievements20.Achievements20._Achievements20__onGetCacheResponse (Runtime class dictionary)
- account_helpers.achievements20.Achievements20 — DECLARES_METHOD → account_helpers.achievements20.Achievements20.getCache (Runtime class dictionary)
- account_helpers.achievements20.Achievements20 — DECLARES_METHOD → account_helpers.achievements20.Achievements20.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.achievements20.Achievements20 — DECLARES_METHOD → account_helpers.achievements20.Achievements20.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.achievements20.Achievements20 — DECLARES_METHOD → account_helpers.achievements20.Achievements20.setAccount (Runtime class dictionary)
- account_helpers.achievements20.Achievements20 — DECLARES_METHOD → account_helpers.achievements20.Achievements20.setAchievementsLayout (Runtime class dictionary)
- account_helpers.achievements20.Achievements20 — DECLARES_METHOD → account_helpers.achievements20.Achievements20.synchronize (Runtime class dictionary)
- account_helpers.achievements20.Achievements20 — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.achievements20.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.achievements20 — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.achievements20 — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:07Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
