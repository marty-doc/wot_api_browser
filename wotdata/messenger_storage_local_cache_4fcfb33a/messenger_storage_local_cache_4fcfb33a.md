# messenger.storage.local_cache runtime API

- Module: messenger.storage.local_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:37Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### messenger.storage.local_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CryptIO", 
    "Event", 
    "FileLocalCache", 
    "ISettingsCache", 
    "PickleIO", 
    "RevCachedStorage", 
    "SimpleCachedStorage", 
    "StorageLocalCache", 
    "_MESSENGER_CACHE_DIR", 
    "_MESSENGER_CACHE_MAX_REV", 
    "_MESSENGER_CACHE_MIN_REV", 
    "_MESSENGER_CACHE_VERSION", 
    "_normalizeRev", 
    "absolute_import", 
    "dependency"
  ]
}

### messenger.storage.local_cache.CryptIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### messenger.storage.local_cache.CryptIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.CryptIO"
}

### messenger.storage.local_cache.CryptIO._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.CryptIO"
}

### messenger.storage.local_cache.FileLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.storage.local_cache.FileLocalCache._buildLocalCachePath

- Kind: method
- Signature: (self, space, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

### messenger.storage.local_cache.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

### messenger.storage.local_cache.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

### messenger.storage.local_cache.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

### messenger.storage.local_cache.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

### messenger.storage.local_cache.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

### messenger.storage.local_cache.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

### messenger.storage.local_cache.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.storage.local_cache.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

### messenger.storage.local_cache.PickleIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### messenger.storage.local_cache.PickleIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.PickleIO"
}

### messenger.storage.local_cache.PickleIO._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.PickleIO"
}

### messenger.storage.local_cache.RevCachedStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_RevCachedStorage__getServerRev", 
    "_RevCachedStorage__isRevRqSent", 
    "_RevCachedStorage__onSyncCompleted", 
    "_RevCachedStorage__record", 
    "_RevCachedStorage__reset", 
    "_RevCachedStorage__rev", 
    "_RevCachedStorage__setServerRev", 
    "_getServerRevKey", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "nextRev", 
    "restoreFromCache", 
    "settingsCache"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__getServerRev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__onSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__setServerRev

- Kind: method
- Signature: (self, rev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage.makeRecordInCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage.nextRev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.RevCachedStorage.restoreFromCache

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

### messenger.storage.local_cache.SimpleCachedStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "onRestoredFromCache", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.storage.local_cache.SimpleCachedStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

### messenger.storage.local_cache.SimpleCachedStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

### messenger.storage.local_cache.SimpleCachedStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

### messenger.storage.local_cache.SimpleCachedStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

### messenger.storage.local_cache.SimpleCachedStorage.makeRecordInCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

### messenger.storage.local_cache.SimpleCachedStorage.restoreFromCache

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

### messenger.storage.local_cache.SimpleCachedStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

### messenger.storage.local_cache.StorageLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_cache", 
    "_getCache", 
    "_setCache", 
    "addRecord", 
    "clear", 
    "popRecord"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### messenger.storage.local_cache.StorageLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

### messenger.storage.local_cache.StorageLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

### messenger.storage.local_cache.StorageLocalCache.addRecord

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

### messenger.storage.local_cache.StorageLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

### messenger.storage.local_cache.StorageLocalCache.popRecord

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

### messenger.storage.local_cache._MESSENGER_CACHE_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.storage.local_cache._MESSENGER_CACHE_MAX_REV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.storage.local_cache._MESSENGER_CACHE_MIN_REV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.storage.local_cache._MESSENGER_CACHE_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.storage.local_cache._normalizeRev

- Kind: function
- Signature: (rev)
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

- messenger.storage.local_cache.CryptIO — DECLARES_METHOD → messenger.storage.local_cache.CryptIO._doRead (Runtime class dictionary)
- messenger.storage.local_cache.CryptIO — DECLARES_METHOD → messenger.storage.local_cache.CryptIO._doWrite (Runtime class dictionary)
- messenger.storage.local_cache.CryptIO — INHERITS → helpers.local_cache.RedirectIO (Runtime class __bases__)
- messenger.storage.local_cache.FileLocalCache — DECLARES_METHOD → messenger.storage.local_cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache — DECLARES_METHOD → messenger.storage.local_cache.FileLocalCache._getCache (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache — DECLARES_METHOD → messenger.storage.local_cache.FileLocalCache._onRead (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache — DECLARES_METHOD → messenger.storage.local_cache.FileLocalCache._setCache (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache — DECLARES_METHOD → messenger.storage.local_cache.FileLocalCache.clear (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache — DECLARES_METHOD → messenger.storage.local_cache.FileLocalCache.read (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache — DECLARES_METHOD → messenger.storage.local_cache.FileLocalCache.write (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.clear (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.delSettings (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.fini (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.getSectionSettings (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.getSetting (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.getVersion (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.init (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.isSynced (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.setSectionSettings (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.setSettings (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.setVersion (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_METHOD → messenger.storage.local_cache.ISettingsCache.update (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache — DECLARES_PROPERTY → messenger.storage.local_cache.ISettingsCache.settings (Runtime property descriptor)
- messenger.storage.local_cache.ISettingsCache — DECLARES_PROPERTY → messenger.storage.local_cache.ISettingsCache.waitForSync (Runtime property descriptor)
- messenger.storage.local_cache.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.local_cache.PickleIO — DECLARES_METHOD → messenger.storage.local_cache.PickleIO._doRead (Runtime class dictionary)
- messenger.storage.local_cache.PickleIO — DECLARES_METHOD → messenger.storage.local_cache.PickleIO._doWrite (Runtime class dictionary)
- messenger.storage.local_cache.PickleIO — INHERITS → helpers.local_cache.RedirectIO (Runtime class __bases__)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__getServerRev (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__onSyncCompleted (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__reset (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__setServerRev (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage.clear (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage.init (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage.nextRev (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.RevCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.local_cache.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.SimpleCachedStorage._getCachedData (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.SimpleCachedStorage._setCachedData (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.SimpleCachedStorage.clear (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.SimpleCachedStorage.init (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.SimpleCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.SimpleCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage — DECLARES_METHOD → messenger.storage.local_cache.SimpleCachedStorage.switch (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.storage.local_cache.StorageLocalCache — DECLARES_METHOD → messenger.storage.local_cache.StorageLocalCache._getCache (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache — DECLARES_METHOD → messenger.storage.local_cache.StorageLocalCache._setCache (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache — DECLARES_METHOD → messenger.storage.local_cache.StorageLocalCache.addRecord (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache — DECLARES_METHOD → messenger.storage.local_cache.StorageLocalCache.clear (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache — DECLARES_METHOD → messenger.storage.local_cache.StorageLocalCache.popRecord (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- messenger.storage.local_cache — IMPORTS → Event (Runtime module namespace reference)
- messenger.storage.local_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:37Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 56 relationships.
