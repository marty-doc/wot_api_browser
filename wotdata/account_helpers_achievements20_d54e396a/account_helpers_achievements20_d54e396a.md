# account_helpers.achievements20 runtime API

- Module: account_helpers.achievements20
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:40Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### account_helpers.achievements20

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 12, 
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
  "owner_class": "account_helpers.achievements20.Achievements20"
}

### account_helpers.achievements20.Achievements20.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20"
}

### account_helpers.achievements20.Achievements20.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20"
}

### account_helpers.achievements20.Achievements20.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20"
}

### account_helpers.achievements20.Achievements20.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20"
}

### account_helpers.achievements20.Achievements20.setAchievementsLayout

- Kind: method
- Signature: (self, layout, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20"
}

### account_helpers.achievements20.Achievements20.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.achievements20.Achievements20"
}

### account_helpers.achievements20.partial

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

### account_helpers.achievements20.synchronizeDicts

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

- 2026-12-12T22:37:04Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
