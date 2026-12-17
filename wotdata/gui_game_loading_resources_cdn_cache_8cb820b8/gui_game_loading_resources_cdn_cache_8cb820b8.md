# gui.game_loading.resources.cdn.cache runtime API

- Module: gui.game_loading.resources.cdn.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:11Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.cdn.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "CDN_CACHE_SYNC_TIMEOUT", 
    "CachePrefetchResult", 
    "CdnCacheParamsModel", 
    "DOWNLOAD_SLIDES_MULTIPLAYER", 
    "GameLoadingCdnCache", 
    "GameLoadingCdnCacheMgr", 
    "IItemsCache", 
    "ILobbyContext", 
    "LocalSlideModel", 
    "NEWBIES_BATTLES_LIMIT", 
    "SequenceCohorts", 
    "SequenceOrders", 
    "_logger", 
    "createConfigModel", 
    "createManifestRecord", 
    "dependency", 
    "history", 
    "isPlayerAccount", 
    "itertools", 
    "loggers", 
    "os", 
    "playerEvents", 
    "random", 
    "typing", 
    "urlparse"
  ]
}

### gui.game_loading.resources.cdn.cache.BaseExternalCache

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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._cancelSync

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onConfigLoaded

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onConfigSaved

- Kind: method
- Signature: (self, url, key, config, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onManifestDownloadFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onManifestParsingFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onResourceLoaded

- Kind: method
- Signature: (self, appName, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onResourceStored

- Kind: method
- Signature: (self, url, key, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onTimeout

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._prefetchEnd

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._prepareToUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._startSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache.decodeConfig

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache.getLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache.prefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache.prefetchStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCache.synced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

### gui.game_loading.resources.cdn.cache.BaseExternalCache.syncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager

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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._createCacheInstance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._destroyCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._onResponse

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._onTimeout

- Kind: method
- Signature: (self, callerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sendResult

- Kind: method
- Signature: (self, callerID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sendResultToCallers

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager", 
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

### gui.game_loading.resources.cdn.cache.CDN_CACHE_SYNC_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.resources.cdn.cache.CachePrefetchResult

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

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "cohort", 
    "configUrl", 
    "isItemsCacheParamsReady", 
    "isReady", 
    "isServerSettingsParamsReady", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isItemsCacheParamsReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.CdnCacheParamsModel"
}

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.CdnCacheParamsModel"
}

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isServerSettingsParamsReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.CdnCacheParamsModel"
}

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.CdnCacheParamsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/models.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.DOWNLOAD_SLIDES_MULTIPLAYER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CACHE_DIR_NAME", 
    "_CONFIGS_DIR_NAME", 
    "_RESOURCES_SUB_DIR_NAME", 
    "_WORKERS_LIMIT", 
    "_createManifest", 
    "_history", 
    "_safeSelectSlideFromSequence", 
    "_selectSlideFromDefaultSequence", 
    "_selectSlideFromSequence", 
    "getLoaded", 
    "load", 
    "nextSlide"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCache"
  ]
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache", 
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
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._history

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._safeSelectSlideFromSequence

- Kind: method
- Signature: (self, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sequence"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._selectSlideFromDefaultSequence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._selectSlideFromSequence

- Kind: method
- Signature: (self, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sequence"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.getLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.nextSlide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "_getCohort", 
    "_getExternalConfigUrl", 
    "_onItemsCacheUpdated", 
    "_onServerSettingsChanged", 
    "_onServerSettingsUpdated", 
    "_onSynced", 
    "_tryToDownload", 
    "destroy", 
    "nextSlide", 
    "onConnected", 
    "onDisconnected", 
    "stopSync"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._getCohort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._getExternalConfigUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onItemsCacheUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onServerSettingsUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onSynced

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._tryToDownload

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.nextSlide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.stopSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/cache.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.cache.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.game_loading.resources.cdn.cache.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

### gui.game_loading.resources.cdn.cache.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

### gui.game_loading.resources.cdn.cache.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

### gui.game_loading.resources.cdn.cache.ILobbyContext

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

### gui.game_loading.resources.cdn.cache.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

### gui.game_loading.resources.cdn.cache.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

### gui.game_loading.resources.cdn.cache.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext", 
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

### gui.game_loading.resources.cdn.cache.LocalSlideModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_historyKey", 
    "historyKey", 
    "isDownloaded"
  ], 
  "bases": [
    "gui.game_loading.resources.models.LocalImageModel"
  ]
}

### gui.game_loading.resources.cdn.cache.LocalSlideModel.historyKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.LocalSlideModel"
}

### gui.game_loading.resources.cdn.cache.LocalSlideModel.isDownloaded

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.LocalSlideModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/models.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.NEWBIES_BATTLES_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.cache.SequenceCohorts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "NEWBIES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDefaults"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.game_loading.resources.cdn.cache.SequenceCohorts.getDefaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.cache.SequenceCohorts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/consts.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.SequenceOrders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "RANDOM", 
    "SUBSEQUENTLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.game_loading.resources.cdn.cache._logger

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

### gui.game_loading.resources.cdn.cache.createConfigModel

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
    "filename": "scripts/client/gui/game_loading/resources/cdn/config.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.createManifestRecord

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

### gui.game_loading.resources.cdn.cache.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.cache.playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._load (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.get (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.load (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._createManifest (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache._startSync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache.close (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.BaseExternalCache.synced (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.BaseExternalCache.syncing (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.BaseExternalCache — INHERITS → web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.CachePrefetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.reset (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isItemsCacheParamsReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isServerSettingsParamsReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._createCache (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._getCohort (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._getExternalConfigUrl (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onItemsCacheUpdated (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onServerSettingsChanged (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onServerSettingsUpdated (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onSynced (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._tryToDownload (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.nextSlide (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.onConnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.stopSync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr — INHERITS → web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._createManifest (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._safeSelectSlideFromSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._selectSlideFromDefaultSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._selectSlideFromSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.getLoaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.load (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.nextSlide (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._history (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache — INHERITS → web.cache.web_cache.BaseExternalCache (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.IItemsCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.IItemsCache.fini (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.IItemsCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.IItemsCache.init (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.IItemsCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.IItemsCache — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.IItemsCache.update (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.IItemsCache — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.IItemsCache — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.IItemsCache.items (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.IItemsCache — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.clear (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.update (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.ILobbyContext — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.LocalSlideModel — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.LocalSlideModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.cache.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.LocalSlideModel — INHERITS → gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.SequenceCohorts — DECLARES_METHOD → gui.game_loading.resources.cdn.cache.SequenceCohorts.getDefaults (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.SequenceCohorts — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.SequenceCohorts — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.SequenceOrders — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.SequenceOrders — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.cache — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_loading.resources.cdn.cache — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache — IMPORTS → gui.game_loading.resources.cdn.history (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache — IMPORTS → itertools (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache — IMPORTS → os (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache — IMPORTS → random (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache — IMPORTS → typing (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache — IMPORTS → urlparse (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:11Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 127 relationships.
