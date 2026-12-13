# account_helpers.client_anonymizer runtime API

- Module: account_helpers.client_anonymizer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:05Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### account_helpers.client_anonymizer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "ClientAnonymizer", 
    "_ANONYMIZER_KEY", 
    "_logger", 
    "_printResponse", 
    "absolute_import", 
    "logging", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.client_anonymizer.ClientAnonymizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClientAnonymizer__onGetCacheResponse", 
    "clear", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setAnonymized", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.client_anonymizer.ClientAnonymizer._ClientAnonymizer__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer.ClientAnonymizer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer.ClientAnonymizer.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer.ClientAnonymizer.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer.ClientAnonymizer.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer.ClientAnonymizer.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer.ClientAnonymizer.setAnonymized

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer.ClientAnonymizer.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer._ANONYMIZER_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.client_anonymizer._logger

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

### account_helpers.client_anonymizer._printResponse

- Kind: function
- Signature: (resultID, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.client_anonymizer.partial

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

### account_helpers.client_anonymizer.synchronizeDicts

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

- account_helpers.client_anonymizer.ClientAnonymizer — DECLARES_METHOD → account_helpers.client_anonymizer.ClientAnonymizer._ClientAnonymizer__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer — DECLARES_METHOD → account_helpers.client_anonymizer.ClientAnonymizer.clear (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer — DECLARES_METHOD → account_helpers.client_anonymizer.ClientAnonymizer.getCache (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer — DECLARES_METHOD → account_helpers.client_anonymizer.ClientAnonymizer.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer — DECLARES_METHOD → account_helpers.client_anonymizer.ClientAnonymizer.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer — DECLARES_METHOD → account_helpers.client_anonymizer.ClientAnonymizer.setAccount (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer — DECLARES_METHOD → account_helpers.client_anonymizer.ClientAnonymizer.setAnonymized (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer — DECLARES_METHOD → account_helpers.client_anonymizer.ClientAnonymizer.synchronize (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_anonymizer.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.client_anonymizer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.client_anonymizer — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.client_anonymizer — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:05Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
