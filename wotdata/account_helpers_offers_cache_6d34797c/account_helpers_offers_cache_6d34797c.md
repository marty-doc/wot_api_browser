# account_helpers.offers.cache runtime API

- Module: account_helpers.offers.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:15Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### account_helpers.offers.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "CdnResourcesCache", 
    "ExternalCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "_CDN_CACHE_DIR", 
    "_CDN_WORKERS", 
    "_logger", 
    "absolute_import", 
    "createManifestRecord", 
    "dependency", 
    "logging", 
    "parse", 
    "typing", 
    "viewitems"
  ]
}

### account_helpers.offers.cache.BaseExternalCache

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

### account_helpers.offers.cache.BaseExternalCache._cancelSync

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._onConfigLoaded

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._onConfigSaved

- Kind: method
- Signature: (self, url, key, config, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._onManifestDownloadFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._onManifestParsingFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._onResourceLoaded

- Kind: method
- Signature: (self, appName, url, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._onResourceStored

- Kind: method
- Signature: (self, url, key, filename, stored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._onTimeout

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._prefetchEnd

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._prepareToUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache._startSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache.decodeConfig

- Kind: method
- Signature: (self, url, rawConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache.getLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache.prefetchEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache.prefetchStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache", 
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

### account_helpers.offers.cache.BaseExternalCache.synced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

### account_helpers.offers.cache.BaseExternalCache.syncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

### account_helpers.offers.cache.BaseExternalCacheManager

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

### account_helpers.offers.cache.BaseExternalCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._createCacheInstance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._destroyCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._onResponse

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._onTimeout

- Kind: method
- Signature: (self, callerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._sendResult

- Kind: method
- Signature: (self, callerID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._sendResultToCallers

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager._sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

### account_helpers.offers.cache.BaseExternalCacheManager.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

### account_helpers.offers.cache.BaseExternalCacheManager.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.BaseExternalCacheManager.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager", 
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

### account_helpers.offers.cache.CdnResourcesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

### account_helpers.offers.cache.CdnResourcesCache._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.CdnResourcesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/cache.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.ExternalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createManifest", 
    "_lobbyCtx", 
    "_offersProvider", 
    "get"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCache"
  ]
}

### account_helpers.offers.cache.ExternalCache._createManifest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ExternalCache", 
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
    "filename": "scripts/client/account_helpers/offers/cache.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.ExternalCache.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ExternalCache", 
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
    "filename": "scripts/client/account_helpers/offers/cache.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.ILobbyContext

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

### account_helpers.offers.cache.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

### account_helpers.offers.cache.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

### account_helpers.offers.cache.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.ILobbyContext", 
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

### account_helpers.offers.cache.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.cache.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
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
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

### account_helpers.offers.cache.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.cache._CDN_CACHE_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.offers.cache._CDN_WORKERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.offers.cache._logger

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

### account_helpers.offers.cache.createManifestRecord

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

### account_helpers.offers.cache.viewitems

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

- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._load (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager.get (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager.load (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_PROPERTY → account_helpers.offers.cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- account_helpers.offers.cache.BaseExternalCacheManager — DECLARES_PROPERTY → account_helpers.offers.cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- account_helpers.offers.cache.BaseExternalCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._createManifest (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache._startSync (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache.close (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_METHOD → account_helpers.offers.cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_PROPERTY → account_helpers.offers.cache.BaseExternalCache.synced (Runtime property descriptor)
- account_helpers.offers.cache.BaseExternalCache — DECLARES_PROPERTY → account_helpers.offers.cache.BaseExternalCache.syncing (Runtime property descriptor)
- account_helpers.offers.cache.BaseExternalCache — INHERITS → web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- account_helpers.offers.cache.CdnResourcesCache — DECLARES_METHOD → account_helpers.offers.cache.CdnResourcesCache._createCache (Runtime class dictionary)
- account_helpers.offers.cache.CdnResourcesCache — INHERITS → web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- account_helpers.offers.cache.ExternalCache — DECLARES_METHOD → account_helpers.offers.cache.ExternalCache._createManifest (Runtime class dictionary)
- account_helpers.offers.cache.ExternalCache — DECLARES_METHOD → account_helpers.offers.cache.ExternalCache.get (Runtime class dictionary)
- account_helpers.offers.cache.ExternalCache — INHERITS → web.cache.web_cache.BaseExternalCache (Runtime class __bases__)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.clear (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getCredentials (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.setCredentials (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.update (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_METHOD → account_helpers.offers.cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext — DECLARES_PROPERTY → account_helpers.offers.cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- account_helpers.offers.cache.ILobbyContext — DECLARES_PROPERTY → account_helpers.offers.cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- account_helpers.offers.cache.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.fini (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.getOffer (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.init (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.start (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.stop (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.cache.IOffersDataProvider.update (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider — DECLARES_PROPERTY → account_helpers.offers.cache.IOffersDataProvider.isSynced (Runtime property descriptor)
- account_helpers.offers.cache.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.offers.cache — IMPORTS → future.moves.urllib.parse (Runtime module namespace reference)
- account_helpers.offers.cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.offers.cache — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.offers.cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:15Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 103 relationships.
