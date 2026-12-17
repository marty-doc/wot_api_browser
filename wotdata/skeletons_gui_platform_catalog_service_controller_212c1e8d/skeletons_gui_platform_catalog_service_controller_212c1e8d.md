# skeletons.gui.platform.catalog_service_controller runtime API

- Module: skeletons.gui.platform.catalog_service_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:28Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### skeletons.gui.platform.catalog_service_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IPurchaseCache", 
    "absolute_import", 
    "adisp"
  ]
}

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache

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

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache", 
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

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache", 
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

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache", 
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

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.getProductCode

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache", 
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

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache", 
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

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.platform.catalog_service_controller.IPurchaseCache — DECLARES_METHOD → skeletons.gui.platform.catalog_service_controller.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache — DECLARES_METHOD → skeletons.gui.platform.catalog_service_controller.IPurchaseCache.fini (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache — DECLARES_METHOD → skeletons.gui.platform.catalog_service_controller.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache — DECLARES_METHOD → skeletons.gui.platform.catalog_service_controller.IPurchaseCache.getProductCode (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache — DECLARES_METHOD → skeletons.gui.platform.catalog_service_controller.IPurchaseCache.init (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache — DECLARES_METHOD → skeletons.gui.platform.catalog_service_controller.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.catalog_service_controller — IMPORTS → adisp (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:28Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
