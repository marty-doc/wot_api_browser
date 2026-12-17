# gui.impl.lobby.awards.prefetch runtime API

- Module: gui.impl.lobby.awards.prefetch
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:19Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.impl.lobby.awards.prefetch

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IPurchaseCache", 
    "PREFETCHERS", 
    "SupportedTokenTypes", 
    "TokenDataPrefetcher", 
    "WebImageHelper", 
    "_IPrefetcher", 
    "_LOCAL_FOLDER_NAME", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "getGfImagePath", 
    "getWebCache", 
    "logging", 
    "typing"
  ]
}

### gui.impl.lobby.awards.prefetch.IPurchaseCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.prefetch.IPurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.IPurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.IPurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.IPurchaseCache.getProductCode

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.IPurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.IPurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.awards.prefetch.SupportedTokenTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_TOKEN", 
    "PROGRESSION_XP_TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.awards.prefetch.TokenDataPrefetcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TokenDataPrefetcher__purchaseCache", 
    "getImageData", 
    "prefetch"
  ], 
  "bases": [
    "gui.impl.lobby.awards.prefetch._IPrefetcher"
  ]
}

### gui.impl.lobby.awards.prefetch.TokenDataPrefetcher.getImageData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.TokenDataPrefetcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.awards.prefetch.TokenDataPrefetcher.prefetch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.TokenDataPrefetcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.awards.prefetch.WebImageHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_WebImageHelper__DEFAULT_TIMEOUT", 
    "_WebImageHelper__callMethod", 
    "_WebImageHelper__callbackDelayer", 
    "_WebImageHelper__callbackMethod", 
    "_WebImageHelper__defLocalDirPath", 
    "_WebImageHelper__imageUrl", 
    "_WebImageHelper__onTimer", 
    "_WebImageHelper__stop", 
    "_WebImageHelper__webCache", 
    "getLocalPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__callMethod

- Kind: method
- Signature: (self, localPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.WebImageHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "localPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/image_notification_helper.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__onTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.WebImageHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/image_notification_helper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.WebImageHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/image_notification_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.WebImageHelper.getLocalPath

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch.WebImageHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.awards.prefetch._IPrefetcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "prefetch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.prefetch._IPrefetcher.prefetch

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.prefetch._IPrefetcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/prefetch.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch._LOCAL_FOLDER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.awards.prefetch._logger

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

### gui.impl.lobby.awards.prefetch.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.getGfImagePath

- Kind: function
- Signature: (imgPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imgPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.prefetch.getWebCache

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
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 68, 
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

- gui.impl.lobby.awards.prefetch.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.IPurchaseCache.fini (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.IPurchaseCache.init (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch.SupportedTokenTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch.TokenDataPrefetcher — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.TokenDataPrefetcher.getImageData (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.TokenDataPrefetcher — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.TokenDataPrefetcher.prefetch (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.TokenDataPrefetcher — INHERITS → gui.impl.lobby.awards.prefetch._IPrefetcher (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch.WebImageHelper — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__callMethod (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.WebImageHelper — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__onTimer (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.WebImageHelper — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__stop (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.WebImageHelper — DECLARES_METHOD → gui.impl.lobby.awards.prefetch.WebImageHelper.getLocalPath (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.WebImageHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch._IPrefetcher — DECLARES_METHOD → gui.impl.lobby.awards.prefetch._IPrefetcher.prefetch (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch._IPrefetcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.awards.prefetch — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.awards.prefetch — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.awards.prefetch — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:19Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 22 relationships.
