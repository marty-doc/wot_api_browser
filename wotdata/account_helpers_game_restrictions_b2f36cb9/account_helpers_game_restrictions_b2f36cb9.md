# account_helpers.game_restrictions runtime API

- Module: account_helpers.game_restrictions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:42Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### account_helpers.game_restrictions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "GameRestrictions", 
    "_CACHE_DIFF_KEY", 
    "_GAME_RESTRICTIONS_KEY", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.game_restrictions.GameRestrictions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GameRestrictions__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.game_restrictions.GameRestrictions._GameRestrictions__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

### account_helpers.game_restrictions.GameRestrictions.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

### account_helpers.game_restrictions.GameRestrictions.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

### account_helpers.game_restrictions.GameRestrictions.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

### account_helpers.game_restrictions.GameRestrictions.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

### account_helpers.game_restrictions._CACHE_DIFF_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.game_restrictions._GAME_RESTRICTIONS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.game_restrictions._logger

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

### account_helpers.game_restrictions.partial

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

### account_helpers.game_restrictions.synchronizeDicts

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

- account_helpers.game_restrictions.GameRestrictions — DECLARES_METHOD → account_helpers.game_restrictions.GameRestrictions._GameRestrictions__onGetCacheResponse (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions — DECLARES_METHOD → account_helpers.game_restrictions.GameRestrictions.getCache (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions — DECLARES_METHOD → account_helpers.game_restrictions.GameRestrictions.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions — DECLARES_METHOD → account_helpers.game_restrictions.GameRestrictions.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions — DECLARES_METHOD → account_helpers.game_restrictions.GameRestrictions.synchronize (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.game_restrictions.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.game_restrictions — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.game_restrictions — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.game_restrictions — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:06Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
