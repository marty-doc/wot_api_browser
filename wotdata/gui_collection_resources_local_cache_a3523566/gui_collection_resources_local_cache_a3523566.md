# gui.collection.resources.local.cache runtime API

- Module: gui.collection.resources.local.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:54Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.collection.resources.local.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CollectionsLocalCacheMgr", 
    "R", 
    "_logger", 
    "backport", 
    "loggers", 
    "typing"
  ]
}

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CollectionsLocalCacheMgr__IMG", 
    "_CollectionsLocalCacheMgr__packImages", 
    "getImagesPaths", 
    "startSync", 
    "stopSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__packImages

- Kind: method
- Signature: (self, imagesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "imagesIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/local/cache.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr.getImagesPaths

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imagesIDs", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/collection/resources/local/cache.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr.startSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/local/cache.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr.stopSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/local/cache.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.local.cache._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.collection.resources.local.cache.CollectionsLocalCacheMgr — DECLARES_METHOD → gui.collection.resources.local.cache.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__packImages (Runtime class dictionary)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr — DECLARES_METHOD → gui.collection.resources.local.cache.CollectionsLocalCacheMgr.getImagesPaths (Runtime class dictionary)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr — DECLARES_METHOD → gui.collection.resources.local.cache.CollectionsLocalCacheMgr.startSync (Runtime class dictionary)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr — DECLARES_METHOD → gui.collection.resources.local.cache.CollectionsLocalCacheMgr.stopSync (Runtime class dictionary)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.local.cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.collection.resources.local.cache — IMPORTS → gui.collection.loggers (Runtime module namespace reference)
- gui.collection.resources.local.cache — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.collection.resources.local.cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:54Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 9 relationships.
