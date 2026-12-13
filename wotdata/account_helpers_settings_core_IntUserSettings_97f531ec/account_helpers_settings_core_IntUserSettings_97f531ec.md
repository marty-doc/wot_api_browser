# account_helpers.settings_core.IntUserSettings runtime API

- Module: account_helpers.settings_core.IntUserSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:44Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### account_helpers.settings_core.IntUserSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountCommands", 
    "IntUserSettings", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "absolute_import", 
    "longToInt32", 
    "partial", 
    "viewitems"
  ]
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_IntUserSettings__onGetCacheResponse", 
    "_IntUserSettings__onGetResponse", 
    "addIntSettings", 
    "delIntSettings", 
    "get", 
    "getCache", 
    "isSynchronized", 
    "onProxyBecomeNonPlayer", 
    "onProxyBecomePlayer", 
    "setProxy", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings._IntUserSettings__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings._IntUserSettings__onGetResponse

- Kind: method
- Signature: (self, statName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.addIntSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.delIntSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.onProxyBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.onProxyBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.setProxy

- Kind: method
- Signature: (self, proxy, syncData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.IntUserSettings.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
}

### account_helpers.settings_core.IntUserSettings.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.settings_core.IntUserSettings.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.settings_core.IntUserSettings.longToInt32

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.settings_core.IntUserSettings.partial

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

### account_helpers.settings_core.IntUserSettings.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings._IntUserSettings__onGetCacheResponse (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings._IntUserSettings__onGetResponse (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.addIntSettings (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.delIntSettings (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.get (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.getCache (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.isSynchronized (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.onProxyBecomeNonPlayer (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.onProxyBecomePlayer (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.setProxy (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — DECLARES_METHOD → account_helpers.settings_core.IntUserSettings.IntUserSettings.synchronize (Runtime class dictionary)
- account_helpers.settings_core.IntUserSettings.IntUserSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.IntUserSettings.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.IntUserSettings — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:08Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 14 relationships.
