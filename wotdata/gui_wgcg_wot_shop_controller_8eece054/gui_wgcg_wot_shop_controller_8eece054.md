# gui.wgcg.wot_shop.controller runtime API

- Module: gui.wgcg.wot_shop.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:08Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.wgcg.wot_shop.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AsyncReturn", 
    "IShopController", 
    "IWotShopController", 
    "IWotShopFetchController", 
    "IWotShopPurchaseController", 
    "WotShopController", 
    "_logger", 
    "dependency", 
    "logging", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.wgcg.wot_shop.controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.wgcg.wot_shop.controller.IShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "buyProduct", 
    "fetchProducts", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.wot_shop.controller.IShopController.buyProduct

- Kind: method
- Signature: (self, storefront, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.wot_shop.controller.IShopController"
}

### gui.wgcg.wot_shop.controller.IShopController.fetchProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.wot_shop.controller.IShopController"
}

### gui.wgcg.wot_shop.controller.IShopController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.wot_shop.controller.IShopController"
}

### gui.wgcg.wot_shop.controller.IWotShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.wgcg.wot_shop.controller.IShopController"
  ]
}

### gui.wgcg.wot_shop.controller.IWotShopFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getProducts"
  ], 
  "bases": [
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

### gui.wgcg.wot_shop.controller.IWotShopFetchController.getProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.wot_shop.controller.IWotShopFetchController"
}

### gui.wgcg.wot_shop.controller.IWotShopPurchaseController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "purchaseProduct"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.wot_shop.controller.IWotShopPurchaseController.purchaseProduct

- Kind: method
- Signature: (self, storefront, productCode, productPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.wot_shop.controller.IWotShopPurchaseController"
}

### gui.wgcg.wot_shop.controller.WotShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_WotShopController__wotShopFetchController", 
    "_WotShopController__wotShopPurchaseController", 
    "buyProduct", 
    "fetchProducts", 
    "fini"
  ], 
  "bases": [
    "gui.wgcg.wot_shop.controller.IWotShopController"
  ]
}

### gui.wgcg.wot_shop.controller.WotShopController.buyProduct

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.wot_shop.controller.WotShopController"
}

### gui.wgcg.wot_shop.controller.WotShopController.fetchProducts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.wot_shop.controller.WotShopController"
}

### gui.wgcg.wot_shop.controller.WotShopController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.wot_shop.controller.WotShopController"
}

### gui.wgcg.wot_shop.controller._logger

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

### gui.wgcg.wot_shop.controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgcg.wot_shop.controller.wg_await

- Kind: function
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

- gui.wgcg.wot_shop.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.IShopController — DECLARES_METHOD → gui.wgcg.wot_shop.controller.IShopController.buyProduct (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IShopController — DECLARES_METHOD → gui.wgcg.wot_shop.controller.IShopController.fetchProducts (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IShopController — DECLARES_METHOD → gui.wgcg.wot_shop.controller.IShopController.fini (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IShopController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.IWotShopController — INHERITS → gui.wgcg.wot_shop.controller.IShopController (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.IWotShopFetchController — DECLARES_METHOD → gui.wgcg.wot_shop.controller.IWotShopFetchController.getProducts (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IWotShopFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.IWotShopPurchaseController — DECLARES_METHOD → gui.wgcg.wot_shop.controller.IWotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IWotShopPurchaseController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.WotShopController — DECLARES_METHOD → gui.wgcg.wot_shop.controller.WotShopController.buyProduct (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.WotShopController — DECLARES_METHOD → gui.wgcg.wot_shop.controller.WotShopController.fetchProducts (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.WotShopController — DECLARES_METHOD → gui.wgcg.wot_shop.controller.WotShopController.fini (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.WotShopController — INHERITS → gui.wgcg.wot_shop.controller.IWotShopController (Runtime class __bases__)
- gui.wgcg.wot_shop.controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgcg.wot_shop.controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.wgcg.wot_shop.controller — IMPORTS → logging (Runtime module namespace reference)
- gui.wgcg.wot_shop.controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:08Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
