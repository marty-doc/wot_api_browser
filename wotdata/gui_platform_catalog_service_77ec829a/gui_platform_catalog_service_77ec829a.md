# gui.platform.catalog_service runtime API

- Module: gui.platform.catalog_service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:37Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.platform.catalog_service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 10, 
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
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

### gui.platform.catalog_service.IPurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

### gui.platform.catalog_service.IPurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

### gui.platform.catalog_service.IPurchaseCache.getProductCode

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

### gui.platform.catalog_service.IPurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

### gui.platform.catalog_service.IPurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

### gui.platform.catalog_service.PurchaseCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

### gui.platform.catalog_service.PurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

### gui.platform.catalog_service.PurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

### gui.platform.catalog_service.PurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

### gui.platform.catalog_service.PurchaseCache.getProductCode

- Kind: method
- Signature: (self, metaData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

### gui.platform.catalog_service.PurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

### gui.platform.catalog_service.PurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

### gui.platform.catalog_service.getPurchaseCache

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:25:37Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
