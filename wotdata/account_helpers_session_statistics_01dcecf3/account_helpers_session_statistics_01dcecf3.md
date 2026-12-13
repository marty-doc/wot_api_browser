# account_helpers.session_statistics runtime API

- Module: account_helpers.session_statistics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:44Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### account_helpers.session_statistics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AccountCommands", 
    "SessionStatistics", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.session_statistics.SessionStatistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SessionStatistics__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetStats", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.session_statistics.SessionStatistics._SessionStatistics__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

### account_helpers.session_statistics.SessionStatistics.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

### account_helpers.session_statistics.SessionStatistics.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

### account_helpers.session_statistics.SessionStatistics.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

### account_helpers.session_statistics.SessionStatistics.resetStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

### account_helpers.session_statistics.SessionStatistics.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

### account_helpers.session_statistics.SessionStatistics.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

### account_helpers.session_statistics.partial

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

### account_helpers.session_statistics.synchronizeDicts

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

- account_helpers.session_statistics.SessionStatistics — DECLARES_METHOD → account_helpers.session_statistics.SessionStatistics._SessionStatistics__onGetCacheResponse (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics — DECLARES_METHOD → account_helpers.session_statistics.SessionStatistics.getCache (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics — DECLARES_METHOD → account_helpers.session_statistics.SessionStatistics.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics — DECLARES_METHOD → account_helpers.session_statistics.SessionStatistics.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics — DECLARES_METHOD → account_helpers.session_statistics.SessionStatistics.resetStats (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics — DECLARES_METHOD → account_helpers.session_statistics.SessionStatistics.setAccount (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics — DECLARES_METHOD → account_helpers.session_statistics.SessionStatistics.synchronize (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.session_statistics.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.session_statistics — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:08Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
