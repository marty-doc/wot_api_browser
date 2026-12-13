# account_helpers.client_epic_meta_game runtime API

- Module: account_helpers.client_epic_meta_game
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:05Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### account_helpers.client_epic_meta_game

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "ClientEpicMetaGame", 
    "LOG_DEBUG_DEV", 
    "absolute_import", 
    "partial", 
    "skipResponse", 
    "synchronizeDicts"
  ]
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ClientEpicMetaGame__DATA_KEY", 
    "_ClientEpicMetaGame__onGetCacheResponse", 
    "_ClientEpicMetaGame__onGetResponse", 
    "becomeNonPlayerState", 
    "get", 
    "getCache", 
    "getStoredDiscount", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetResponse

- Kind: method
- Signature: (self, itemName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.becomeNonPlayerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.get

- Kind: method
- Signature: (self, itemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.getStoredDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.client_epic_meta_game.partial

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

### account_helpers.client_epic_meta_game.skipResponse

- Kind: function
- Signature: (resultID, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.client_epic_meta_game.synchronizeDicts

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

- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetResponse (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.get (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.getCache (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.getStoredDiscount (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.setAccount (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_METHOD → account_helpers.client_epic_meta_game.ClientEpicMetaGame.synchronize (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — DECLARES_PROPERTY → account_helpers.client_epic_meta_game.ClientEpicMetaGame.becomeNonPlayerState (Runtime property descriptor)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_epic_meta_game.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_epic_meta_game — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:05Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 13 relationships.
