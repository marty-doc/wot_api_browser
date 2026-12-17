# gui.game_loading.resources.cdn.images runtime API

- Module: gui.game_loading.resources.cdn.images
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:12Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.cdn.images

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BaseResources", 
    "CdnImagesResources", 
    "GameLoadingCdnCacheMgr", 
    "LocalSlideModel", 
    "_logger", 
    "loggers", 
    "typing"
  ]
}

### gui.game_loading.resources.cdn.images.BaseResources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "get", 
    "onConnected", 
    "onDisconnected", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.cdn.images.BaseResources.destroy

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.images.BaseResources.get

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.images.BaseResources.onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.images.BaseResources.onDisconnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.images.BaseResources.reset

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.cdn.images.CdnImagesResources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cdnCacheMgr", 
    "destroy", 
    "get", 
    "onConnected", 
    "onDisconnected"
  ], 
  "bases": [
    "gui.game_loading.resources.base.BaseResources"
  ]
}

### gui.game_loading.resources.cdn.images.CdnImagesResources.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.CdnImagesResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/images.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.images.CdnImagesResources.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.CdnImagesResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/images.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.images.CdnImagesResources.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.CdnImagesResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/images.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.images.CdnImagesResources.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.CdnImagesResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/images.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr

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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._getCohort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._getExternalConfigUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onItemsCacheUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onServerSettingsUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onSynced

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._tryToDownload

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.nextSlide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.stopSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr", 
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

### gui.game_loading.resources.cdn.images.LocalSlideModel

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

### gui.game_loading.resources.cdn.images.LocalSlideModel.historyKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.images.LocalSlideModel"
}

### gui.game_loading.resources.cdn.images.LocalSlideModel.isDownloaded

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.images.LocalSlideModel", 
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

### gui.game_loading.resources.cdn.images._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.resources.cdn.images.BaseResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.BaseResources.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.BaseResources.get (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.BaseResources.onConnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.BaseResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.BaseResources.reset (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.images.CdnImagesResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.CdnImagesResources.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.CdnImagesResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.CdnImagesResources.get (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.CdnImagesResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.CdnImagesResources.onConnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.CdnImagesResources — DECLARES_METHOD → gui.game_loading.resources.cdn.images.CdnImagesResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.CdnImagesResources — INHERITS → gui.game_loading.resources.base.BaseResources (Runtime class __bases__)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._createCache (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._getCohort (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._getExternalConfigUrl (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onItemsCacheUpdated (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onServerSettingsChanged (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onServerSettingsUpdated (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onSynced (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._tryToDownload (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.nextSlide (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.onConnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — DECLARES_METHOD → gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.stopSync (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr — INHERITS → web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.game_loading.resources.cdn.images.LocalSlideModel — DECLARES_METHOD → gui.game_loading.resources.cdn.images.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.LocalSlideModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.images.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.images.LocalSlideModel — INHERITS → gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.resources.cdn.images — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.images — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.images — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:12Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 31 relationships.
