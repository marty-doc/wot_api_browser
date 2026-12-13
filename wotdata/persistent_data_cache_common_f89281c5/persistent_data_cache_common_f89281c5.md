# persistent_data_cache_common runtime API

- Module: persistent_data_cache_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:13Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### persistent_data_cache_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "DEFAULT_SAVING_TIMEOUT", 
    "ForceCreatingPDCManager", 
    "SoftException", 
    "_g_manager", 
    "_logger", 
    "absolute_import", 
    "cached_data", 
    "caches", 
    "common", 
    "configs", 
    "data_providers", 
    "defaultSerializer", 
    "events", 
    "fini", 
    "getLogger", 
    "init", 
    "isEnabled", 
    "load", 
    "manager", 
    "save", 
    "serializers", 
    "start", 
    "typing", 
    "wg_async"
  ]
}

### persistent_data_cache_common.DEFAULT_SAVING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### persistent_data_cache_common.ForceCreatingPDCManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_loadData"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.DefaultPDCManager"
  ]
}

### persistent_data_cache_common.ForceCreatingPDCManager._loadData

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.ForceCreatingPDCManager"
}

### persistent_data_cache_common.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### persistent_data_cache_common._logger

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

### persistent_data_cache_common.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache_common.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache_common.init

- Kind: function
- Signature: (mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache_common.isEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache_common.load

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache_common.save

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache_common.start

- Kind: function
- Signature: ()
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

- persistent_data_cache_common.ForceCreatingPDCManager — DECLARES_METHOD → persistent_data_cache_common.ForceCreatingPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache_common.ForceCreatingPDCManager — INHERITS → persistent_data_cache_common.manager.DefaultPDCManager (Runtime class __bases__)
- persistent_data_cache_common.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- persistent_data_cache_common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache_common — IMPORTS → persistent_data_cache_common.cached_data (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → persistent_data_cache_common.caches (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → persistent_data_cache_common.common (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → persistent_data_cache_common.configs (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → persistent_data_cache_common.data_providers (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → persistent_data_cache_common.events (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → persistent_data_cache_common.manager (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → persistent_data_cache_common.serializers (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → typing (Runtime module namespace reference)
- persistent_data_cache_common — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:13Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 14 relationships.
