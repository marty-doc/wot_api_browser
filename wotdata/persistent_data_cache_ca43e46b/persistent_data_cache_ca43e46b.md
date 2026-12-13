# persistent_data_cache runtime API

- Module: persistent_data_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:11Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### persistent_data_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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
  "attribute_count": 7, 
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
  "attribute_count": 4, 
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
  "owner_class": "persistent_data_cache.ClientForceCreatingPDCManager"
}

### persistent_data_cache.DefaultPDCEventsDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "persistent_data_cache.DefaultPDCEventsDispatcher"
}

### persistent_data_cache.DefaultPDCManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager._register

- Kind: method
- Signature: (self, name, factory, serializer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager.load

- Kind: method
- Signature: (self, name, factory, serializer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager.save

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "persistent_data_cache.DefaultPDCache"
}

### persistent_data_cache.DefaultPDCache._isFileExist

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCache"
}

### persistent_data_cache.DefaultPDCache._loadCachedData

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCache"
}

### persistent_data_cache.DefaultPDCache._saveCachedData

- Kind: method
- Signature: (self, filePath, cachedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.DefaultPDCache"
}

### persistent_data_cache.ExitCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 11, 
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
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache._tryToDeleteCacheFile

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache._tryToSaveCachedData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache._tryToSerializeData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache.save

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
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
  "callable": true
}

### persistent_data_cache.commonInit

- Kind: function
- Signature: (mgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.getClientPDCVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.getEventsDispatcher

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.getForceCreatingParam

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.hasPDCOffParam

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.init

- Kind: function
- Signature: (scriptsConfig, engineConfig, userPreferences, gameLoadingStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.load

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.save

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.start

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

- 2026-12-13T12:35:11Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 36 relationships.
