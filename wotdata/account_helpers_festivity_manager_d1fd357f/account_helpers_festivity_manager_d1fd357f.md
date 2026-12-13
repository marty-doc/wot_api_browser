# account_helpers.festivity_manager runtime API

- Module: account_helpers.festivity_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:06Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### account_helpers.festivity_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "FestivityManager", 
    "IFestivityFactory", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.festivity_manager.FestivityManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FestivityManager__onGetCacheResponse", 
    "_FestivityManager__onGetResponse", 
    "_festivityFactory", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.festivity_manager.FestivityManager._FestivityManager__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager._FestivityManager__onGetResponse

- Kind: method
- Signature: (self, itemName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.get

- Kind: method
- Signature: (self, itemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.IFestivityFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.festivity_manager.IFestivityFactory.getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.IFestivityFactory"
}

### account_helpers.festivity_manager.IFestivityFactory.getProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.IFestivityFactory"
}

### account_helpers.festivity_manager.IFestivityFactory.getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.festivity_manager.IFestivityFactory"
}

### account_helpers.festivity_manager._logger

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

### account_helpers.festivity_manager.partial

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

### account_helpers.festivity_manager.synchronizeDicts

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

- account_helpers.festivity_manager.FestivityManager — DECLARES_METHOD → account_helpers.festivity_manager.FestivityManager._FestivityManager__onGetCacheResponse (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager — DECLARES_METHOD → account_helpers.festivity_manager.FestivityManager._FestivityManager__onGetResponse (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager — DECLARES_METHOD → account_helpers.festivity_manager.FestivityManager.get (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager — DECLARES_METHOD → account_helpers.festivity_manager.FestivityManager.getCache (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager — DECLARES_METHOD → account_helpers.festivity_manager.FestivityManager.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager — DECLARES_METHOD → account_helpers.festivity_manager.FestivityManager.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager — DECLARES_METHOD → account_helpers.festivity_manager.FestivityManager.synchronize (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.festivity_manager.IFestivityFactory — DECLARES_METHOD → account_helpers.festivity_manager.IFestivityFactory.getController (Runtime class dictionary)
- account_helpers.festivity_manager.IFestivityFactory — DECLARES_METHOD → account_helpers.festivity_manager.IFestivityFactory.getProcessor (Runtime class dictionary)
- account_helpers.festivity_manager.IFestivityFactory — DECLARES_METHOD → account_helpers.festivity_manager.IFestivityFactory.getRequester (Runtime class dictionary)
- account_helpers.festivity_manager.IFestivityFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.festivity_manager.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.festivity_manager — EXPOSES_RUNTIME_INSTANCE → logging.RootLogger (Instance found in module global namespace)
- account_helpers.festivity_manager — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.festivity_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.festivity_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:06Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 17 relationships.
