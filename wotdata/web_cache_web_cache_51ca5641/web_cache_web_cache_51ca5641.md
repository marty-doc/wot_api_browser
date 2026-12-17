# web.cache.web_cache runtime API

- Module: web.cache.web_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:22Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### web.cache.web_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ApplicationStorage", 
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "BigWorld", 
    "CachePrefetchResult", 
    "CacheStates", 
    "Event", 
    "EventManager", 
    "IWebExternalCache", 
    "LOG_CURRENT_EXCEPTION", 
    "WebDownloader", 
    "WebExternalCache", 
    "_WORKERS_LIMIT", 
    "_logger", 
    "absolute_import", 
    "createManifestRecord", 
    "generateKey", 
    "hashlib", 
    "itertools", 
    "json", 
    "logging", 
    "os", 
    "parse", 
    "partial", 
    "safeCancelCallback", 
    "typing", 
    "viewitems"
  ]
}

### web.cache.web_cache.ApplicationStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addApp", 
    "addAppFile", 
    "close", 
    "getApp", 
    "getAppFiles", 
    "getApps", 
    "isAppFileExist", 
    "isFileExist", 
    "load", 
    "removeApp", 
    "removeAppFile", 
    "restartWorker", 
    "rootDirPath", 
    "stopWorker", 
    "stopped"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.ApplicationStorage.addApp

- Kind: method
- Signature: (self, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.addAppFile

- Kind: method
- Signature: (self, appName, key, data, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appName", 
      "key", 
      "data", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.getApp

- Kind: method
- Signature: (self, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.getAppFiles

- Kind: method
- Signature: (self, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.getApps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.isAppFileExist

- Kind: method
- Signature: (self, appName, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appName", 
      "filename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.isFileExist

- Kind: method
- Signature: (self, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.removeApp

- Kind: method
- Signature: (self, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.removeAppFile

- Kind: method
- Signature: (self, appName, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appName", 
      "filename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.restartWorker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "workersLimit", 
      "queueLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.rootDirPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.stopWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.ApplicationStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.ApplicationStorage.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.BaseExternalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_CONFIGS_DIR_NAME", 
    "_EXTERNAL_CONFIG_URL", 
    "_cancelSync", 
    "_createManifest", 
    "_onConfigLoaded", 
    "_onConfigSaved", 
    "_onManifestDownloadFailed", 
    "_onManifestParsingFailed", 
    "_onResourceLoaded", 
    "_onResourceStored", 
    "_onTimeout", 
    "_prefetchEnd", 
    "_prepareToUpdate", 
    "_startSync", 
    "close", 
    "decodeConfig", 
    "getLoaded", 
    "prefetchEnd", 
    "prefetchStart", 
    "synced", 
    "syncing"
  ], 
  "bases": [
    "web.cache.web_cache.WebExternalCache"
  ]
}

### web.cache.web_cache.BaseExternalCache._cancelSync

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._onConfigLoaded

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "rawConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._onConfigSaved

- Kind: method
- Signature: (self, url, key, config, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "url", 
      "key", 
      "config", 
      "filename", 
      "stored"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._onManifestDownloadFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._onManifestParsingFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._onResourceLoaded

- Kind: method
- Signature: (self, appName, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "appName", 
      "url", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._onResourceStored

- Kind: method
- Signature: (self, url, key, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "url", 
      "key", 
      "filename", 
      "stored"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._onTimeout

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.cache.web_cache.BaseExternalCache._prefetchEnd

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._prepareToUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "manifest"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache._startSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-5"
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache.decodeConfig

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "rawConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache.getLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache.prefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache.prefetchStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0.0"
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCache.synced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache.syncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "_createCacheInstance", 
    "_destroyCache", 
    "_load", 
    "_onResponse", 
    "_onTimeout", 
    "_registerCaller", 
    "_sendResult", 
    "_sendResultToCallers", 
    "_sync", 
    "destroy", 
    "get", 
    "isSynced", 
    "isSyncing", 
    "load", 
    "restart", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.BaseExternalCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._createCacheInstance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._destroyCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._onResponse

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._onTimeout

- Kind: method
- Signature: (self, callerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "caller", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._sendResult

- Kind: method
- Signature: (self, callerID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callerID", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._sendResultToCallers

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager._sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.BaseExternalCacheManager.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.CachePrefetchResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.CacheStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "INITIALIZED", 
    "SYNCED", 
    "SYNCING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### web.cache.web_cache.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.EventManager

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

### web.cache.web_cache.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.EventManager", 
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

### web.cache.web_cache.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.EventManager"
}

### web.cache.web_cache.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.EventManager", 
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

### web.cache.web_cache.IWebExternalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WebDownloader__onDownload", 
    "close", 
    "download", 
    "downloadLowPriority", 
    "setPause", 
    "stopped"
  ], 
  "bases": [
    "helpers.web.downloader.IDownloader"
  ]
}

### web.cache.web_cache.WebDownloader._WebDownloader__onDownload

- Kind: method
- Signature: (self, url, callback, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebDownloader", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "url", 
      "callback", 
      "data", 
      "lastModified", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebDownloader.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebDownloader.download

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebDownloader.downloadLowPriority

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebDownloader.setPause

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebDownloader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebDownloader.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.WebDownloader"
}

### web.cache.web_cache.WebExternalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_WebExternalCache__checkPrefetchEnd", 
    "_WebExternalCache__closeDownloader", 
    "_WebExternalCache__onManifestLoaded", 
    "_onResourceLoaded", 
    "_onResourceStored", 
    "close", 
    "get", 
    "getRelativeFromAbsolute", 
    "getRelativePath", 
    "load", 
    "loadCustomUrls", 
    "prefetchEnd", 
    "prefetchStart", 
    "rootDirPath", 
    "setPause", 
    "stopWorkers", 
    "update"
  ], 
  "bases": [
    "web.web_external_cache.IWebExternalCache"
  ]
}

### web.cache.web_cache.WebExternalCache._WebExternalCache__checkPrefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache._WebExternalCache__closeDownloader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache._WebExternalCache__onManifestLoaded

- Kind: method
- Signature: (self, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache._onResourceLoaded

- Kind: method
- Signature: (self, appName, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "appName", 
      "url", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache._onResourceStored

- Kind: method
- Signature: (self, url, key, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "url", 
      "key", 
      "filename", 
      "stored"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.getRelativeFromAbsolute

- Kind: method
- Signature: (self, absolute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "absolute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.getRelativePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.loadCustomUrls

- Kind: method
- Signature: (self, urls, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "urls", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.prefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.prefetchStart

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.rootDirPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.setPause

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.stopWorkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.WebExternalCache.update

- Kind: method
- Signature: (self, manifest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_cache.WebExternalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "manifest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache._WORKERS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### web.cache.web_cache._logger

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

### web.cache.web_cache.createManifestRecord

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "appName", 
      "host", 
      "files", 
      "code", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "OK", 
      "SUCCESS"
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.generateKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "url", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callbackID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_cache.viewitems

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

- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.addApp (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.addAppFile (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.close (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.getApp (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.getAppFiles (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.getApps (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.isAppFileExist (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.isFileExist (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.load (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.removeApp (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.removeAppFile (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.restartWorker (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_METHOD → web.cache.web_cache.ApplicationStorage.stopWorker (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage — DECLARES_PROPERTY → web.cache.web_cache.ApplicationStorage.rootDirPath (Runtime property descriptor)
- web.cache.web_cache.ApplicationStorage — DECLARES_PROPERTY → web.cache.web_cache.ApplicationStorage.stopped (Runtime property descriptor)
- web.cache.web_cache.ApplicationStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._load (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager.get (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager.load (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_METHOD → web.cache.web_cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_PROPERTY → web.cache.web_cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- web.cache.web_cache.BaseExternalCacheManager — DECLARES_PROPERTY → web.cache.web_cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- web.cache.web_cache.BaseExternalCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._createManifest (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache._startSync (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache.close (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_METHOD → web.cache.web_cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache — DECLARES_PROPERTY → web.cache.web_cache.BaseExternalCache.synced (Runtime property descriptor)
- web.cache.web_cache.BaseExternalCache — DECLARES_PROPERTY → web.cache.web_cache.BaseExternalCache.syncing (Runtime property descriptor)
- web.cache.web_cache.BaseExternalCache — INHERITS → web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- web.cache.web_cache.CachePrefetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.CacheStates — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.EventManager — DECLARES_METHOD → web.cache.web_cache.EventManager.clear (Runtime class dictionary)
- web.cache.web_cache.EventManager — DECLARES_METHOD → web.cache.web_cache.EventManager.register (Runtime class dictionary)
- web.cache.web_cache.EventManager — DECLARES_PROPERTY → web.cache.web_cache.EventManager.hasAnyListener (Runtime property descriptor)
- web.cache.web_cache.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.Event — DECLARES_METHOD → web.cache.web_cache.Event.clear (Runtime class dictionary)
- web.cache.web_cache.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- web.cache.web_cache.IWebExternalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.WebDownloader — DECLARES_METHOD → web.cache.web_cache.WebDownloader._WebDownloader__onDownload (Runtime class dictionary)
- web.cache.web_cache.WebDownloader — DECLARES_METHOD → web.cache.web_cache.WebDownloader.close (Runtime class dictionary)
- web.cache.web_cache.WebDownloader — DECLARES_METHOD → web.cache.web_cache.WebDownloader.download (Runtime class dictionary)
- web.cache.web_cache.WebDownloader — DECLARES_METHOD → web.cache.web_cache.WebDownloader.downloadLowPriority (Runtime class dictionary)
- web.cache.web_cache.WebDownloader — DECLARES_METHOD → web.cache.web_cache.WebDownloader.setPause (Runtime class dictionary)
- web.cache.web_cache.WebDownloader — DECLARES_PROPERTY → web.cache.web_cache.WebDownloader.stopped (Runtime property descriptor)
- web.cache.web_cache.WebDownloader — INHERITS → helpers.web.downloader.IDownloader (Runtime class __bases__)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache._WebExternalCache__checkPrefetchEnd (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache._WebExternalCache__closeDownloader (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache._WebExternalCache__onManifestLoaded (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache._onResourceLoaded (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache._onResourceStored (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.close (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.get (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.getRelativeFromAbsolute (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.getRelativePath (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.load (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.loadCustomUrls (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.prefetchEnd (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.prefetchStart (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.setPause (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.stopWorkers (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_METHOD → web.cache.web_cache.WebExternalCache.update (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache — DECLARES_PROPERTY → web.cache.web_cache.WebExternalCache.rootDirPath (Runtime property descriptor)
- web.cache.web_cache.WebExternalCache — INHERITS → web.web_external_cache.IWebExternalCache (Runtime class __bases__)
- web.cache.web_cache.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.cache.web_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- web.cache.web_cache — IMPORTS → future.moves.urllib.parse (Runtime module namespace reference)
- web.cache.web_cache — IMPORTS → hashlib (Runtime module namespace reference)
- web.cache.web_cache — IMPORTS → itertools (Runtime module namespace reference)
- web.cache.web_cache — IMPORTS → json (Runtime module namespace reference)
- web.cache.web_cache — IMPORTS → logging (Runtime module namespace reference)
- web.cache.web_cache — IMPORTS → os (Runtime module namespace reference)
- web.cache.web_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:22Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 98 relationships.
