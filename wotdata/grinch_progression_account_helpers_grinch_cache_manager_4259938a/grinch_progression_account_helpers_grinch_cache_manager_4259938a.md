# grinch_progression.account_helpers.grinch_cache_manager runtime API

- Module: grinch_progression.account_helpers.grinch_cache_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:03Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### grinch_progression.account_helpers.grinch_cache_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "GrinchCacheManager", 
    "PDATA_KEY", 
    "_SyncDataKeys", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "synchronizeDicts", 
    "typing"
  ]
}

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getProgression", 
    "isChapterStepClaimed", 
    "isStepClaimed", 
    "onDisconnected", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.getProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.isChapterStepClaimed

- Kind: method
- Signature: (self, chapterDataInt, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterDataInt", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.account_helpers.grinch_cache_manager.PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.account_helpers.grinch_cache_manager._SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch_progression.account_helpers.grinch_cache_manager._logger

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

### grinch_progression.account_helpers.grinch_cache_manager.synchronizeDicts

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.ALL (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.getIterator (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.hasKey (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.hasValue (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.getProgression (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.isChapterStepClaimed (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.isStepClaimed (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.onDisconnected (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager — DECLARES_METHOD → grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.synchronize (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.account_helpers.grinch_cache_manager._SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.account_helpers.grinch_cache_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.account_helpers.grinch_cache_manager — IMPORTS → logging (Runtime module namespace reference)
- grinch_progression.account_helpers.grinch_cache_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:03Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
