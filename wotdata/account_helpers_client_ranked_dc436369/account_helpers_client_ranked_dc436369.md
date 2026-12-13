# account_helpers.client_ranked runtime API

- Module: account_helpers.client_ranked
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:05Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### account_helpers.client_ranked

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "ClientRanked", 
    "LOG_DEBUG_DEV", 
    "_skipResponse", 
    "absolute_import", 
    "partial", 
    "season_common", 
    "synchronizeDicts", 
    "time_utils"
  ]
}

### account_helpers.client_ranked.ClientRanked

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ClientRanked__onGetCacheResponse", 
    "_ClientRanked__onGetResponse", 
    "get", 
    "getCache", 
    "getConfigs", 
    "getSeason", 
    "isEnabled", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.client_ranked.ClientRanked._ClientRanked__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked._ClientRanked__onGetResponse

- Kind: method
- Signature: (self, itemName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.get

- Kind: method
- Signature: (self, itemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.getConfigs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.ClientRanked.synchronize

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_ranked.ClientRanked"
}

### account_helpers.client_ranked.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.client_ranked._skipResponse

- Kind: function
- Signature: (resultID, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.client_ranked.partial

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

### account_helpers.client_ranked.synchronizeDicts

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

- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked._ClientRanked__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked._ClientRanked__onGetResponse (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.get (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.getCache (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.getConfigs (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.getSeason (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.isEnabled (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.setAccount (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — DECLARES_METHOD → account_helpers.client_ranked.ClientRanked.synchronize (Runtime class dictionary)
- account_helpers.client_ranked.ClientRanked — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_ranked.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_ranked — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.client_ranked — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- account_helpers.client_ranked — IMPORTS → season_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:05Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
