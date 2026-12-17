# persistent_data_cache runtime API

- Module: persistent_data_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:11Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### persistent_data_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BasePDCConfig", 
    "BigWorld", 
    "ClientForceCreatingPDCManager", 
    "DefaultPDCEventsDispatcher", 
    "DefaultPDCManager", 
    "DefaultPDCache", 
    "ExitCode", 
    "PDC_CACHE_FILE_PATH", 
    "PDC_CREATE_ARG", 
    "PDC_OFF_ARG", 
    "ThreadSavingPDCache", 
    "_eventDispatcher", 
    "_logger", 
    "absolute_import", 
    "caches", 
    "commonFini", 
    "commonInit", 
    "configs", 
    "constants", 
    "fault_tolerance", 
    "fini", 
    "getClientPDCVersion", 
    "getEventsDispatcher", 
    "getForceCreatingParam", 
    "getLogger", 
    "hasPDCOffParam", 
    "init", 
    "load", 
    "manager", 
    "save", 
    "start", 
    "sys", 
    "typing", 
    "version"
  ]
}

### persistent_data_cache.BasePDCConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "cacheFilePath", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.ClientForceCreatingPDCManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_start"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.ForceCreatingPDCManager"
  ]
}

### persistent_data_cache.ClientForceCreatingPDCManager._start

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ClientForceCreatingPDCManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache.DefaultPDCEventsDispatcher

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

### persistent_data_cache.DefaultPDCEventsDispatcher.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCEventsDispatcher", 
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

### persistent_data_cache.DefaultPDCManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_cache", 
    "_dataCreateTiming", 
    "_dataProviders", 
    "_loadData", 
    "_logger", 
    "_register", 
    "_start", 
    "_started", 
    "fini", 
    "load", 
    "save", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.DefaultPDCManager._loadData

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/manager.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCManager._register

- Kind: method
- Signature: (self, name, factory, serializer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "factory", 
      "serializer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/manager.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCManager._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/manager.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/manager.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCManager.load

- Kind: method
- Signature: (self, name, factory, serializer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "factory", 
      "serializer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCManager.save

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache.DefaultPDCManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_deleteFile", 
    "_isFileExist", 
    "_loadCachedData", 
    "_saveCachedData"
  ], 
  "bases": [
    "persistent_data_cache_common.caches.BasePDCache"
  ]
}

### persistent_data_cache.DefaultPDCache._deleteFile

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCache._isFileExist

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCache._loadCachedData

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.DefaultPDCache._saveCachedData

- Kind: method
- Signature: (self, filePath, cachedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filePath", 
      "cachedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.ExitCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FAILED", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### persistent_data_cache.PDC_CACHE_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.PDC_CREATE_ARG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.PDC_OFF_ARG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.ThreadSavingPDCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_startJob", 
    "_threadWorker", 
    "_tryToDeleteCacheFile", 
    "_tryToSaveCachedData", 
    "_tryToSerializeData", 
    "destroy", 
    "save"
  ], 
  "bases": [
    "persistent_data_cache_common.caches.DefaultPDCache"
  ]
}

### persistent_data_cache.ThreadSavingPDCache._startJob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "func", 
      "callback", 
      "errorResult"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/persistent_data_cache/caches.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.ThreadSavingPDCache._tryToDeleteCacheFile

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache.ThreadSavingPDCache._tryToSaveCachedData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache.ThreadSavingPDCache._tryToSerializeData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache.ThreadSavingPDCache.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/caches.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.ThreadSavingPDCache.save

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache._logger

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

### persistent_data_cache.commonFini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/__init__.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.commonInit

- Kind: function
- Signature: (mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mgr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/__init__.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.getClientPDCVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/version.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.getEventsDispatcher

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/__init__.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.getForceCreatingParam

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/common.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### persistent_data_cache.hasPDCOffParam

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.init

- Kind: function
- Signature: (scriptsConfig, engineConfig, userPreferences, gameLoadingStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "scriptsConfig", 
      "engineConfig", 
      "userPreferences", 
      "gameLoadingStep"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.load

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "factory", 
      "serializer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/persistent_data_cache_common/__init__.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.save

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/__init__.py", 
    "first_line": 41, 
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

- persistent_data_cache.BasePDCConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache.ClientForceCreatingPDCManager — DECLARES_METHOD → persistent_data_cache.ClientForceCreatingPDCManager._start (Runtime class dictionary)
- persistent_data_cache.ClientForceCreatingPDCManager — INHERITS → persistent_data_cache_common.manager.ForceCreatingPDCManager (Runtime class __bases__)
- persistent_data_cache.DefaultPDCEventsDispatcher — DECLARES_METHOD → persistent_data_cache.DefaultPDCEventsDispatcher.fini (Runtime class dictionary)
- persistent_data_cache.DefaultPDCEventsDispatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache.DefaultPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache.DefaultPDCManager._register (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache.DefaultPDCManager._start (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache.DefaultPDCManager.fini (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache.DefaultPDCManager.load (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache.DefaultPDCManager.save (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager — DECLARES_METHOD → persistent_data_cache.DefaultPDCManager.start (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache.DefaultPDCache — DECLARES_METHOD → persistent_data_cache.DefaultPDCache._deleteFile (Runtime class dictionary)
- persistent_data_cache.DefaultPDCache — DECLARES_METHOD → persistent_data_cache.DefaultPDCache._isFileExist (Runtime class dictionary)
- persistent_data_cache.DefaultPDCache — DECLARES_METHOD → persistent_data_cache.DefaultPDCache._loadCachedData (Runtime class dictionary)
- persistent_data_cache.DefaultPDCache — DECLARES_METHOD → persistent_data_cache.DefaultPDCache._saveCachedData (Runtime class dictionary)
- persistent_data_cache.DefaultPDCache — INHERITS → persistent_data_cache_common.caches.BasePDCache (Runtime class __bases__)
- persistent_data_cache.ExitCode — INHERITS → enum.IntEnum (Runtime class __bases__)
- persistent_data_cache.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.ThreadSavingPDCache._startJob (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.ThreadSavingPDCache._tryToDeleteCacheFile (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.ThreadSavingPDCache._tryToSaveCachedData (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.ThreadSavingPDCache._tryToSerializeData (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.ThreadSavingPDCache.destroy (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.ThreadSavingPDCache.save (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache — INHERITS → persistent_data_cache_common.caches.DefaultPDCache (Runtime class __bases__)
- persistent_data_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- persistent_data_cache — IMPORTS → constants (Runtime module namespace reference)
- persistent_data_cache — IMPORTS → persistent_data_cache.caches (Runtime module namespace reference)
- persistent_data_cache — IMPORTS → persistent_data_cache.configs (Runtime module namespace reference)
- persistent_data_cache — IMPORTS → persistent_data_cache.fault_tolerance (Runtime module namespace reference)
- persistent_data_cache — IMPORTS → persistent_data_cache.manager (Runtime module namespace reference)
- persistent_data_cache — IMPORTS → persistent_data_cache.version (Runtime module namespace reference)
- persistent_data_cache — IMPORTS → sys (Runtime module namespace reference)
- persistent_data_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:11Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 36 relationships.
