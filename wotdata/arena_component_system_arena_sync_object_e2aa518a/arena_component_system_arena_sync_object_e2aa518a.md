# arena_component_system.arena_sync_object runtime API

- Module: arena_component_system.arena_sync_object
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:22Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### arena_component_system.arena_sync_object

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ArenaSyncObject", 
    "AttributeDict", 
    "LOG_ERROR", 
    "absolute_import", 
    "defaultdict", 
    "synchronizeDicts", 
    "viewitems"
  ]
}

### arena_component_system.arena_sync_object.ArenaSyncObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_TYPE_DELIMITER", 
    "_ArenaSyncObject__processChangeList", 
    "_ArenaSyncObject__processDiffPath", 
    "addCallback", 
    "getData", 
    "removeCallback", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_sync_object.ArenaSyncObject._ArenaSyncObject__processChangeList

- Kind: method
- Signature: (self, changeList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_sync_object.ArenaSyncObject._ArenaSyncObject__processDiffPath

- Kind: method
- Signature: (self, diffpath, changeList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diffpath", 
      "changeList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_sync_object.ArenaSyncObject.addCallback

- Kind: method
- Signature: (self, syncEntryID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncEntryID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_sync_object.ArenaSyncObject.getData

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_sync_object.ArenaSyncObject.removeCallback

- Kind: method
- Signature: (self, syncEntryID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncEntryID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_sync_object.ArenaSyncObject.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_sync_object.AttributeDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### arena_component_system.arena_sync_object.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.arena_sync_object.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### arena_component_system.arena_sync_object.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_sync_object.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.arena_sync_object.ArenaSyncObject — DECLARES_METHOD → arena_component_system.arena_sync_object.ArenaSyncObject._ArenaSyncObject__processChangeList (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject — DECLARES_METHOD → arena_component_system.arena_sync_object.ArenaSyncObject._ArenaSyncObject__processDiffPath (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject — DECLARES_METHOD → arena_component_system.arena_sync_object.ArenaSyncObject.addCallback (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject — DECLARES_METHOD → arena_component_system.arena_sync_object.ArenaSyncObject.getData (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject — DECLARES_METHOD → arena_component_system.arena_sync_object.ArenaSyncObject.removeCallback (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject — DECLARES_METHOD → arena_component_system.arena_sync_object.ArenaSyncObject.synchronize (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_sync_object.AttributeDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- arena_component_system.arena_sync_object.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:22Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 9 relationships.
