# skeletons.gui.platform.product_fetch_controller runtime API

- Module: skeletons.gui.platform.product_fetch_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:03Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### skeletons.gui.platform.product_fetch_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IPlatformRequestController", 
    "IProductFetchController", 
    "ISubscriptionProductsFetchController", 
    "IUserSubscriptionsFetchController", 
    "IWotShopFetchController", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.platform.product_fetch_controller.IPlatformRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.platform.product_fetch_controller.IPlatformRequestController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IPlatformRequestController"
}

### skeletons.gui.platform.product_fetch_controller.IPlatformRequestController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IPlatformRequestController"
}

### skeletons.gui.platform.product_fetch_controller.IProductFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getProducts", 
    "reset"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

### skeletons.gui.platform.product_fetch_controller.IProductFetchController.getProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
}

### skeletons.gui.platform.product_fetch_controller.IProductFetchController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
}

### skeletons.gui.platform.product_fetch_controller.ISubscriptionProductsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

### skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

### skeletons.gui.platform.product_fetch_controller.IWotShopFetchController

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

### skeletons.gui.platform.product_fetch_controller.IWotShopFetchController.getProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IWotShopFetchController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.platform.product_fetch_controller.IPlatformRequestController — DECLARES_METHOD → skeletons.gui.platform.product_fetch_controller.IPlatformRequestController.fini (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IPlatformRequestController — DECLARES_METHOD → skeletons.gui.platform.product_fetch_controller.IPlatformRequestController.init (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IPlatformRequestController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller.IProductFetchController — DECLARES_METHOD → skeletons.gui.platform.product_fetch_controller.IProductFetchController.getProducts (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IProductFetchController — DECLARES_METHOD → skeletons.gui.platform.product_fetch_controller.IProductFetchController.reset (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IProductFetchController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller.ISubscriptionProductsFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller.IWotShopFetchController — DECLARES_METHOD → skeletons.gui.platform.product_fetch_controller.IWotShopFetchController.getProducts (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IWotShopFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:03Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
