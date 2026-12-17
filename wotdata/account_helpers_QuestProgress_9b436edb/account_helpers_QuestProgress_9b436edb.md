# account_helpers.QuestProgress runtime API

- Module: account_helpers.QuestProgress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:19Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### account_helpers.QuestProgress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AccountCommands", 
    "PMProgressKeys", 
    "QuestProgress", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.QuestProgress.PMProgressKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PM2_PROGRESS", 
    "PM3_PROGRESS", 
    "PM4_PROGRESS", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### account_helpers.QuestProgress.QuestProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_QuestProgress__onGetCacheResponse", 
    "_QuestProgress__onGetItemsResponse", 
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

### account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/QuestProgress.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetItemsResponse

- Kind: method
- Signature: (self, itemsType, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress", 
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
    "filename": "scripts/client/account_helpers/QuestProgress.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.QuestProgress.QuestProgress.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress", 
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
    "filename": "scripts/client/account_helpers/QuestProgress.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.QuestProgress.QuestProgress.getItems

- Kind: method
- Signature: (self, itemsType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemsType", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/QuestProgress.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.QuestProgress.QuestProgress.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/QuestProgress.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.QuestProgress.QuestProgress.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/QuestProgress.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.QuestProgress.QuestProgress.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/QuestProgress.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.QuestProgress.QuestProgress.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/QuestProgress.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.QuestProgress.partial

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

### account_helpers.QuestProgress.synchronizeDicts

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

- account_helpers.QuestProgress.PMProgressKeys — INHERITS → __builtin__.str (Runtime class __bases__)
- account_helpers.QuestProgress.PMProgressKeys — INHERITS → enum.Enum (Runtime class __bases__)
- account_helpers.QuestProgress.QuestProgress — DECLARES_METHOD → account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetCacheResponse (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress — DECLARES_METHOD → account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetItemsResponse (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress — DECLARES_METHOD → account_helpers.QuestProgress.QuestProgress.getCache (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress — DECLARES_METHOD → account_helpers.QuestProgress.QuestProgress.getItems (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress — DECLARES_METHOD → account_helpers.QuestProgress.QuestProgress.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress — DECLARES_METHOD → account_helpers.QuestProgress.QuestProgress.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress — DECLARES_METHOD → account_helpers.QuestProgress.QuestProgress.setAccount (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress — DECLARES_METHOD → account_helpers.QuestProgress.QuestProgress.synchronize (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.QuestProgress.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.QuestProgress — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:19Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
