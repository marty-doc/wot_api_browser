# gui.game_control.wot_plus.service_record_customization.local_fallback_cache runtime API

- Module: gui.game_control.wot_plus.service_record_customization.local_fallback_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:01Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CachePrefetchResult", 
    "IResourceCacheManager", 
    "LocalResourceCacheManager", 
    "R", 
    "_updateConfig", 
    "absolute_import", 
    "backport", 
    "fallbackModel", 
    "getConfig", 
    "typing"
  ]
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.CachePrefetchResult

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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager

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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getConfigModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.isCacheReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager", 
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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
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
    "isSynced", 
    "isSyncing", 
    "registerCaller", 
    "sync"
  ], 
  "bases": [
    "gui.game_control.wot_plus.service_record_customization.IResourceCacheManager"
  ]
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getConfigModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.isCacheReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.registerCaller

- Kind: method
- Signature: (self, caller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "caller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager", 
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
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/local_fallback_cache.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache._updateConfig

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

### gui.game_control.wot_plus.service_record_customization.local_fallback_cache.getConfig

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.CachePrefetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getConfigModel (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.getRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.isCacheReady (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager.registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.IResourceCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager._createCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getConfigModel (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.getRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.isCacheReady (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.isSynced (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.sync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager.isSyncing (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache.LocalResourceCacheManager — INHERITS → gui.game_control.wot_plus.service_record_customization.IResourceCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.local_fallback_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:01Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 31 relationships.
