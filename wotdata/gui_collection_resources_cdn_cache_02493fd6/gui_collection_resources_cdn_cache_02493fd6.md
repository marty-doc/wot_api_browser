# gui.collection.resources.cdn.cache runtime API

- Module: gui.collection.resources.cdn.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:52Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### gui.collection.resources.cdn.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "BigWorld", 
    "CachePrefetchResult", 
    "CacheStates", 
    "CdnCacheParamsModel", 
    "CollectionsCdnCache", 
    "CollectionsCdnCacheMgr", 
    "ICollectionsSystemController", 
    "ILobbyContext", 
    "ImageModel", 
    "_g_config", 
    "_getConfig", 
    "_logger", 
    "_updateConfig", 
    "createConfigModel", 
    "createManifestRecord", 
    "dependency", 
    "first", 
    "loggers", 
    "typing", 
    "urlparse"
  ]
}

### gui.collection.resources.cdn.cache.BaseExternalCache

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

### gui.collection.resources.cdn.cache.BaseExternalCache._cancelSync

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._onConfigLoaded

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._onConfigSaved

- Kind: method
- Signature: (self, url, key, config, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._onManifestDownloadFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._onManifestParsingFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._onResourceLoaded

- Kind: method
- Signature: (self, appName, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._onResourceStored

- Kind: method
- Signature: (self, url, key, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._onTimeout

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._prefetchEnd

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._prepareToUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache._startSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache.decodeConfig

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache.getLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache.prefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache.prefetchStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache", 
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

### gui.collection.resources.cdn.cache.BaseExternalCache.synced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

### gui.collection.resources.cdn.cache.BaseExternalCache.syncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

### gui.collection.resources.cdn.cache.BaseExternalCacheManager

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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._createCacheInstance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._destroyCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._onResponse

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._onTimeout

- Kind: method
- Signature: (self, callerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._sendResult

- Kind: method
- Signature: (self, callerID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._sendResultToCallers

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.collection.resources.cdn.cache.CachePrefetchResult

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

### gui.collection.resources.cdn.cache.CacheStates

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

### gui.collection.resources.cdn.cache.CdnCacheParamsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "configUrl", 
    "isReady", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.resources.cdn.cache.CdnCacheParamsModel.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.CdnCacheParamsModel"
}

### gui.collection.resources.cdn.cache.CdnCacheParamsModel.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CdnCacheParamsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/models.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CollectionsCdnCache__CDN_CACHE_DIR", 
    "_CollectionsCdnCache__CDN_WORKERS", 
    "_CollectionsCdnCache__collectionsSystem", 
    "_createManifest", 
    "_prepareToUpdate", 
    "_startSync", 
    "getImages"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCache"
  ]
}

### gui.collection.resources.cdn.cache.CollectionsCdnCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCache._prepareToUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "manifest"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCache._startSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCache.getImages

- Kind: method
- Signature: (self, imagesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "imagesIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_CollectionsCdnCacheMgr__getExternalConfigUrl", 
    "_CollectionsCdnCacheMgr__lobbyCtx", 
    "_CollectionsCdnCacheMgr__onServerSettingsChanged", 
    "_CollectionsCdnCacheMgr__onSynced", 
    "_CollectionsCdnCacheMgr__packImages", 
    "_CollectionsCdnCacheMgr__tryToDownload", 
    "_CollectionsCdnCacheMgr__update", 
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "getImagesPaths", 
    "startSync", 
    "stopSync"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__getExternalConfigUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onSynced

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__packImages

- Kind: method
- Signature: (self, images)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "images"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__tryToDownload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.getImagesPaths

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imagesIDs", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.startSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.stopSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reverseSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "requiredCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.resources.cdn.cache.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

### gui.collection.resources.cdn.cache.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

### gui.collection.resources.cdn.cache.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ImageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ImageModel__id", 
    "_ImageModel__imageCacheKey", 
    "getGFPath", 
    "group", 
    "id", 
    "isDownloaded", 
    "name", 
    "sub", 
    "url"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.collection.resources.cdn.cache.ImageModel.getGFPath

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ImageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/models.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.ImageModel.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.ImageModel"
}

### gui.collection.resources.cdn.cache.ImageModel.isDownloaded

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.cdn.cache.ImageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/models.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache._getConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache._logger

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

### gui.collection.resources.cdn.cache._updateConfig

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.createConfigModel

- Kind: function
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/config.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.cdn.cache.createManifestRecord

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

### gui.collection.resources.cdn.cache.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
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

- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._load (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager.get (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager.load (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._createManifest (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache._startSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache.close (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.BaseExternalCache.synced (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCache — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.BaseExternalCache.syncing (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCache — INHERITS → web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- gui.collection.resources.cdn.cache.CachePrefetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.CacheStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.CdnCacheParamsModel — DECLARES_METHOD → gui.collection.resources.cdn.cache.CdnCacheParamsModel.reset (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CdnCacheParamsModel — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.CdnCacheParamsModel.isReady (Runtime property descriptor)
- gui.collection.resources.cdn.cache.CdnCacheParamsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__getExternalConfigUrl (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onServerSettingsChanged (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onSynced (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__packImages (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__tryToDownload (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__update (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._createCache (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.getImagesPaths (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.startSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.stopSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr — INHERITS → web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.collection.resources.cdn.cache.CollectionsCdnCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCache._createManifest (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCache._prepareToUpdate (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCache._startSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCache — DECLARES_METHOD → gui.collection.resources.cdn.cache.CollectionsCdnCache.getImages (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCache — INHERITS → web.cache.web_cache.BaseExternalCache (Runtime class __bases__)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_METHOD → gui.collection.resources.cdn.cache.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.collection.resources.cdn.cache.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.clear (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.update (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.collection.resources.cdn.cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.collection.resources.cdn.cache.ILobbyContext — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.collection.resources.cdn.cache.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.ImageModel — DECLARES_METHOD → gui.collection.resources.cdn.cache.ImageModel.getGFPath (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ImageModel — DECLARES_METHOD → gui.collection.resources.cdn.cache.ImageModel.isDownloaded (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ImageModel — DECLARES_PROPERTY → gui.collection.resources.cdn.cache.ImageModel.id (Runtime property descriptor)
- gui.collection.resources.cdn.cache.ImageModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.collection.resources.cdn.cache — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.collection.resources.cdn.cache — IMPORTS → gui.collection.loggers (Runtime module namespace reference)
- gui.collection.resources.cdn.cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.collection.resources.cdn.cache — IMPORTS → typing (Runtime module namespace reference)
- gui.collection.resources.cdn.cache — IMPORTS → urlparse (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:52Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 122 relationships.
