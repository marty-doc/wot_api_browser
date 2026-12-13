# gui.platform.products_fetcher runtime API

- Module: gui.platform.products_fetcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:37Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ISubscriptionProductsFetchController", 
    "IUserSubscriptionsFetchController", 
    "IWotShopFetchController", 
    "SubscriptionProductsFetchController", 
    "UserSubscriptionsFetchController", 
    "WotShopFetcherController", 
    "controller", 
    "fetch_result", 
    "getProductFetchControllers", 
    "product_descriptor", 
    "subscriptions", 
    "typing", 
    "user_subscriptions", 
    "wot_shop"
  ]
}

### gui.platform.products_fetcher.ISubscriptionProductsFetchController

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

### gui.platform.products_fetcher.IUserSubscriptionsFetchController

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

### gui.platform.products_fetcher.IWotShopFetchController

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

### gui.platform.products_fetcher.IWotShopFetchController.getProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.IWotShopFetchController"
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SubscriptionProductsFetchController__onWotPlusChanged", 
    "_updateDescriptorsMap", 
    "_wotPlusCtrl", 
    "defaultProductDescriptor", 
    "fini", 
    "init", 
    "platformParams", 
    "productIDToDescriptor"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.ProductsFetchController"
  ]
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController._SubscriptionProductsFetchController__onWotPlusChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController._updateDescriptorsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_connectionMgr", 
    "_requestSubscriptions", 
    "_webCtrl", 
    "_wotPlusCtrl", 
    "fini", 
    "getSubscriptions", 
    "init", 
    "platformFetchCtx", 
    "reset"
  ], 
  "bases": [
    "skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController"
  ]
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController._requestSubscriptions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController.getSubscriptions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

### gui.platform.products_fetcher.WotShopFetcherController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createDescriptors", 
    "_fetchResultType", 
    "accountLimitsDescriptor", 
    "categoriesDescriptor", 
    "dataGetKey", 
    "downloadRequired", 
    "getProducts", 
    "platformFetchCtx", 
    "productDescriptor"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.ProductsFetchController", 
    "skeletons.gui.platform.product_fetch_controller.IWotShopFetchController"
  ]
}

### gui.platform.products_fetcher.WotShopFetcherController._createDescriptors

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

### gui.platform.products_fetcher.WotShopFetcherController._fetchResultType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

### gui.platform.products_fetcher.WotShopFetcherController.getProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

### gui.platform.products_fetcher.getProductFetchControllers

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

- gui.platform.products_fetcher.ISubscriptionProductsFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.IUserSubscriptionsFetchController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.IWotShopFetchController — DECLARES_METHOD → gui.platform.products_fetcher.IWotShopFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.IWotShopFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.SubscriptionProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.SubscriptionProductsFetchController._SubscriptionProductsFetchController__onWotPlusChanged (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.SubscriptionProductsFetchController._updateDescriptorsMap (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.SubscriptionProductsFetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.SubscriptionProductsFetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController — INHERITS → gui.platform.products_fetcher.controller.ProductsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.UserSubscriptionsFetchController._requestSubscriptions (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.UserSubscriptionsFetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.UserSubscriptionsFetchController.getSubscriptions (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.UserSubscriptionsFetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.UserSubscriptionsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.WotShopFetcherController — DECLARES_METHOD → gui.platform.products_fetcher.WotShopFetcherController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.WotShopFetcherController — DECLARES_METHOD → gui.platform.products_fetcher.WotShopFetcherController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.WotShopFetcherController — DECLARES_PROPERTY → gui.platform.products_fetcher.WotShopFetcherController._fetchResultType (Runtime property descriptor)
- gui.platform.products_fetcher.WotShopFetcherController — INHERITS → gui.platform.products_fetcher.controller.ProductsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.WotShopFetcherController — INHERITS → skeletons.gui.platform.product_fetch_controller.IWotShopFetchController (Runtime class __bases__)
- gui.platform.products_fetcher — IMPORTS → gui.platform.products_fetcher.controller (Runtime module namespace reference)
- gui.platform.products_fetcher — IMPORTS → gui.platform.products_fetcher.fetch_result (Runtime module namespace reference)
- gui.platform.products_fetcher — IMPORTS → gui.platform.products_fetcher.product_descriptor (Runtime module namespace reference)
- gui.platform.products_fetcher — IMPORTS → gui.platform.products_fetcher.subscriptions (Runtime module namespace reference)
- gui.platform.products_fetcher — IMPORTS → gui.platform.products_fetcher.user_subscriptions (Runtime module namespace reference)
- gui.platform.products_fetcher — IMPORTS → gui.platform.products_fetcher.wot_shop (Runtime module namespace reference)
- gui.platform.products_fetcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:37Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 27 relationships.
