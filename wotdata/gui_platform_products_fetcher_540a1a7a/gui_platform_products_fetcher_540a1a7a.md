# gui.platform.products_fetcher runtime API

- Module: gui.platform.products_fetcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:23Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 0, 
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
  "attribute_count": 0, 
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
  "attribute_count": 1, 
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
  "owner_class": "gui.platform.products_fetcher.IWotShopFetchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showWaiting"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/platform/product_fetch_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController._updateDescriptorsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.SubscriptionProductsFetchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/user_subscriptions/controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController.getSubscriptions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/user_subscriptions/controller.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.UserSubscriptionsFetchController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/user_subscriptions/controller.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.WotShopFetcherController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/wot_shop/controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showWaiting"
    ], 
    "code_flags": 75, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/platform/products_fetcher/wot_shop/controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.getProductFetchControllers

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
    "filename": "scripts/client/gui/platform/products_fetcher/__init__.py", 
    "first_line": 18, 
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

- 2026-12-17T12:26:23Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 27 relationships.
