# account_helpers.QuestProgress runtime API

- Module: account_helpers.QuestProgress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:44Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### account_helpers.QuestProgress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 16, 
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
  "attribute_count": 13, 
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
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

### account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetItemsResponse

- Kind: method
- Signature: (self, itemsType, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

### account_helpers.QuestProgress.QuestProgress.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

### account_helpers.QuestProgress.QuestProgress.getItems

- Kind: method
- Signature: (self, itemsType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

### account_helpers.QuestProgress.QuestProgress.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

### account_helpers.QuestProgress.QuestProgress.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

### account_helpers.QuestProgress.QuestProgress.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

### account_helpers.QuestProgress.QuestProgress.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

### account_helpers.QuestProgress.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true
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

- 2026-12-12T22:37:07Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
