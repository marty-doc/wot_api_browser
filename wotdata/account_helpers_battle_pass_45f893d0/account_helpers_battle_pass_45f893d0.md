# account_helpers.battle_pass runtime API

- Module: account_helpers.battle_pass
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:40Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### account_helpers.battle_pass

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountCommands", 
    "BATTLE_PASS_PDATA_KEY", 
    "BattlePassManager", 
    "_handleNonPlayerIgnoreState", 
    "_logger", 
    "_makeProxy", 
    "absolute_import", 
    "getargspec", 
    "logging", 
    "partial", 
    "synchronizeDicts", 
    "wraps"
  ]
}

### account_helpers.battle_pass.BATTLE_PASS_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.battle_pass.BattlePassManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassManager__onGetCacheResponse", 
    "activateChapter", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.battle_pass.BattlePassManager._BattlePassManager__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

### account_helpers.battle_pass.BattlePassManager.activateChapter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

### account_helpers.battle_pass.BattlePassManager.getCache

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

### account_helpers.battle_pass.BattlePassManager.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

### account_helpers.battle_pass.BattlePassManager.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

### account_helpers.battle_pass.BattlePassManager.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

### account_helpers.battle_pass._handleNonPlayerIgnoreState

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.battle_pass._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.RootLogger"
}

### account_helpers.battle_pass._makeProxy

- Kind: function
- Signature: (callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.battle_pass.getargspec

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.battle_pass.partial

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

### account_helpers.battle_pass.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.battle_pass.wraps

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

- account_helpers.battle_pass.BattlePassManager — DECLARES_METHOD → account_helpers.battle_pass.BattlePassManager._BattlePassManager__onGetCacheResponse (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager — DECLARES_METHOD → account_helpers.battle_pass.BattlePassManager.activateChapter (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager — DECLARES_METHOD → account_helpers.battle_pass.BattlePassManager.getCache (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager — DECLARES_METHOD → account_helpers.battle_pass.BattlePassManager.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager — DECLARES_METHOD → account_helpers.battle_pass.BattlePassManager.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager — DECLARES_METHOD → account_helpers.battle_pass.BattlePassManager.synchronize (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.battle_pass.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.battle_pass — EXPOSES_RUNTIME_INSTANCE → logging.RootLogger (Instance found in module global namespace)
- account_helpers.battle_pass — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.battle_pass — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:04Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 11 relationships.
