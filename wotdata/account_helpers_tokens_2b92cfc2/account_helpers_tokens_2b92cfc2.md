# account_helpers.tokens runtime API

- Module: account_helpers.tokens
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:47Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### account_helpers.tokens

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "Tokens", 
    "_getProxy", 
    "absolute_import", 
    "deprecated", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.tokens.Tokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Tokens__onGetCacheResponse", 
    "acceptBoxRerollRewards", 
    "getCache", 
    "getInfoLootBox", 
    "getToken", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "openLootBox", 
    "rerollBox", 
    "resetLootBoxStatistics", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.tokens.Tokens._Tokens__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.acceptBoxRerollRewards

- Kind: method
- Signature: (self, boxID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.getInfoLootBox

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.getToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.openLootBox

- Kind: method
- Signature: (self, boxID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.rerollBox

- Kind: method
- Signature: (self, boxID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.resetLootBoxStatistics

- Kind: method
- Signature: (self, boxIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens._getProxy

- Kind: function
- Signature: (callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.tokens.deprecated

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.tokens.partial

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

### account_helpers.tokens.synchronizeDicts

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

- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens._Tokens__onGetCacheResponse (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.acceptBoxRerollRewards (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.getCache (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.getInfoLootBox (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.getToken (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.openLootBox (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.rerollBox (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.resetLootBoxStatistics (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.setAccount (Runtime class dictionary)
- account_helpers.tokens.Tokens — DECLARES_METHOD → account_helpers.tokens.Tokens.synchronize (Runtime class dictionary)
- account_helpers.tokens.Tokens — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.tokens.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.tokens — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:09Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.
