# account_helpers.ClientBattleRoyale runtime API

- Module: account_helpers.ClientBattleRoyale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:05Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### account_helpers.ClientBattleRoyale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "ClientBattleRoyale", 
    "LOG_DEBUG_DEV", 
    "_skipResponse", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClientBattleRoyale__DATA_KEY", 
    "_ClientBattleRoyale__onGetCacheResponse", 
    "_ClientBattleRoyale__onGetResponse", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetResponse

- Kind: method
- Signature: (self, itemName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.get

- Kind: method
- Signature: (self, itemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.ClientBattleRoyale._skipResponse

- Kind: function
- Signature: (resultID, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.ClientBattleRoyale.partial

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

### account_helpers.ClientBattleRoyale.synchronizeDicts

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

- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetCacheResponse (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetResponse (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.get (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.getCache (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.setAccount (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — DECLARES_METHOD → account_helpers.ClientBattleRoyale.ClientBattleRoyale.synchronize (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.ClientBattleRoyale.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.ClientBattleRoyale — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:05Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.
