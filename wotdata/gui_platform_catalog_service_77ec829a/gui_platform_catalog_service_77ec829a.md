# gui.platform.catalog_service runtime API

- Module: gui.platform.catalog_service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:21Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.platform.catalog_service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IPurchaseCache", 
    "PurchaseCache", 
    "controller", 
    "getPurchaseCache"
  ]
}

### gui.platform.catalog_service.IPurchaseCache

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

### gui.platform.catalog_service.IPurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache", 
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

### gui.platform.catalog_service.IPurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache", 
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

### gui.platform.catalog_service.IPurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache", 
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

### gui.platform.catalog_service.IPurchaseCache.getProductCode

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache", 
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

### gui.platform.catalog_service.IPurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache", 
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

### gui.platform.catalog_service.IPurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache", 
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

### gui.platform.catalog_service.PurchaseCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PurchaseCache__constructFullUrl", 
    "_PurchaseCache__lobbyContext", 
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
  ]
}

### gui.platform.catalog_service.PurchaseCache._PurchaseCache__constructFullUrl

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.PurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.PurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.PurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.PurchaseCache.getProductCode

- Kind: method
- Signature: (self, metaData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "metaData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.PurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/controller.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.catalog_service.PurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache", 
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

### gui.platform.catalog_service.getPurchaseCache

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/catalog_service/__init__.py", 
    "first_line": 10, 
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

- gui.platform.catalog_service.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.IPurchaseCache.fini (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.IPurchaseCache.init (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.PurchaseCache._PurchaseCache__constructFullUrl (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.PurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.PurchaseCache.fini (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.PurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.PurchaseCache.getProductCode (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.PurchaseCache.init (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache — DECLARES_METHOD → gui.platform.catalog_service.PurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache — INHERITS → skeletons.gui.platform.catalog_service_controller.IPurchaseCache (Runtime class __bases__)
- gui.platform.catalog_service — IMPORTS → gui.platform.catalog_service.controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:21Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
