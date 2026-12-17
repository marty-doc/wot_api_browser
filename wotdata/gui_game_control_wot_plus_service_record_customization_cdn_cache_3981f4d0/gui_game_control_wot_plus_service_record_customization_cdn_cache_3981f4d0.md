# gui.game_control.wot_plus.service_record_customization.cdn_cache runtime API

- Module: gui.game_control.wot_plus.service_record_customization.cdn_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:01Z
- Symbols: 112
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus.service_record_customization.cdn_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "CachePrefetchResult", 
    "CdnResourcesCacheManager", 
    "ILobbyContext", 
    "IResourceCacheManager", 
    "ResMgr", 
    "ServiceRecordCustomizationCache", 
    "_logger", 
    "_updateConfig", 
    "absolute_import", 
    "createManifestRecord", 
    "dependency", 
    "getClientLanguage", 
    "getConfig", 
    "logging", 
    "os", 
    "typing", 
    "urlparse", 
    "viewitems"
  ]
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache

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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._cancelSync

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onConfigLoaded

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onConfigSaved

- Kind: method
- Signature: (self, url, key, config, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onManifestDownloadFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onManifestParsingFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onResourceLoaded

- Kind: method
- Signature: (self, appName, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onResourceStored

- Kind: method
- Signature: (self, url, key, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onTimeout

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._prefetchEnd

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._prepareToUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._startSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.decodeConfig

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.getLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.prefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.prefetchStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.synced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache"
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.syncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache"
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager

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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._createCacheInstance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._destroyCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._onResponse

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._onTimeout

- Kind: method
- Signature: (self, callerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._sendResult

- Kind: method
- Signature: (self, callerID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._sendResultToCallers

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CachePrefetchResult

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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_CDN_CACHE_DIR", 
    "_CDN_WORKERS", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "getBackground", 
    "getBackgrounds", 
    "getConfigModel", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "getRibbons", 
    "isCacheReady", 
    "registerCaller"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager", 
    "gui.game_control.wot_plus.service_record_customization.IResourceCacheManager"
  ]
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getConfigModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.isCacheReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "caller", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext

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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext"
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext"
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext", 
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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getBackground", 
    "getBackgrounds", 
    "getConfigModel", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "getRibbons", 
    "isCacheReady", 
    "registerCaller"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getConfigModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.isCacheReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "caller", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CONFIGS_DIR_NAME", 
    "_createManifest", 
    "_getHostAndPathFromURL", 
    "_langCode", 
    "_lobbyCtx", 
    "_onManifestDownloadFailed", 
    "_onManifestParsingFailed", 
    "_processFailedManifest", 
    "_restoreManifestFromLocalConfig"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCache"
  ]
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache", 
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
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._getHostAndPathFromURL

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._onManifestDownloadFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._onManifestParsingFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._processFailedManifest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._restoreManifestFromLocalConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/cdn_cache.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache._updateConfig

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "config", 
      "cache", 
      "local"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.createManifestRecord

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

### gui.game_control.wot_plus.service_record_customization.cdn_cache.getClientLanguage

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
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.getConfig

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
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/__init__.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.cdn_cache.viewitems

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

- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._load (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.get (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.load (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._createManifest (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache._startSync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.close (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.synced (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache.syncing (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.BaseExternalCache — INHERITS → web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CachePrefetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager._createCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getConfigModel (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.getRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.isCacheReady (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager.registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — INHERITS → gui.game_control.wot_plus.service_record_customization.IResourceCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.CdnResourcesCacheManager — INHERITS → web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getConfigModel (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.getRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.isCacheReady (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager.registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.IResourceCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._createManifest (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._getHostAndPathFromURL (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._onManifestDownloadFailed (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._onManifestParsingFailed (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._processFailedManifest (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache._restoreManifestFromLocalConfig (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.cdn_cache.ServiceRecordCustomizationCache — INHERITS → web.cache.web_cache.BaseExternalCache (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.cdn_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.service_record_customization.cdn_cache — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.cdn_cache — IMPORTS → future.moves.urllib.parse (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.cdn_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.cdn_cache — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.cdn_cache — IMPORTS → os (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.cdn_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:01Z | runtime_introspection | Read-only REPL inventory: 112 symbols and 113 relationships.
