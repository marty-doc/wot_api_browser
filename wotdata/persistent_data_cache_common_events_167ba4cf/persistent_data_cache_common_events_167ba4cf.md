# persistent_data_cache_common.events runtime API

- Module: persistent_data_cache_common.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:14Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### persistent_data_cache_common.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DefaultPDCEventsDispatcher", 
    "EventManager", 
    "SafeEvent", 
    "absolute_import"
  ]
}

### persistent_data_cache_common.events.DefaultPDCEventsDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_manager", 
    "fini", 
    "onCacheDataSavingStarted", 
    "onCachedDataLoaded", 
    "onCachedDataSaved", 
    "onDataDeserialized", 
    "onFailedToLoadCachedData", 
    "onFailedToSaveCachedData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.events.DefaultPDCEventsDispatcher.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.events.DefaultPDCEventsDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/events.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.events.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.events.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.events.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.events.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.events.EventManager"
}

### persistent_data_cache_common.events.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.events.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.events.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- persistent_data_cache_common.events.DefaultPDCEventsDispatcher — DECLARES_METHOD → persistent_data_cache_common.events.DefaultPDCEventsDispatcher.fini (Runtime class dictionary)
- persistent_data_cache_common.events.DefaultPDCEventsDispatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.events.EventManager — DECLARES_METHOD → persistent_data_cache_common.events.EventManager.clear (Runtime class dictionary)
- persistent_data_cache_common.events.EventManager — DECLARES_METHOD → persistent_data_cache_common.events.EventManager.register (Runtime class dictionary)
- persistent_data_cache_common.events.EventManager — DECLARES_PROPERTY → persistent_data_cache_common.events.EventManager.hasAnyListener (Runtime property descriptor)
- persistent_data_cache_common.events.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.events.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:14Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
