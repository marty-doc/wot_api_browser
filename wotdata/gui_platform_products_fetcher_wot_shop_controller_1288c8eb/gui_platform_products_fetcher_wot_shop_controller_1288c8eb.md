# gui.platform.products_fetcher.wot_shop.controller runtime API

- Module: gui.platform.products_fetcher.wot_shop.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:29Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.wot_shop.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AccountLimitsDescriptor", 
    "CategoriesDescriptor", 
    "IWotShopFetchController", 
    "ProductDescriptor", 
    "ProductsFetchController", 
    "WotShopFetchResult", 
    "WotShopFetcherController", 
    "WotShopGetStorefrontProductsCtx", 
    "_logger", 
    "logging"
  ]
}

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "limitedQuantity", 
    "personalCount", 
    "personalLimit", 
    "purchaseAllowed"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.limitedQuantity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.personalCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.personalLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.purchaseAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "code", 
    "metadata"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor.code

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController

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

### gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController.getProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController", 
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

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "categories", 
    "category", 
    "currencyName", 
    "description", 
    "discountPrice", 
    "entitlements", 
    "originalPrice", 
    "price", 
    "productCode", 
    "productID", 
    "promotion", 
    "purchasable"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.categories

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.currencyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.discountPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.entitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.originalPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.productCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.productID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.promotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.purchasable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createDescriptors", 
    "_requestProducts", 
    "_webCtrl", 
    "dataGetKey", 
    "defaultProductDescriptor", 
    "downloadRequired", 
    "getProducts", 
    "platformFetchCtx", 
    "platformParams", 
    "productIDToDescriptor", 
    "reset"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.FetchController", 
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController._createDescriptors

- Kind: method
- Signature: (self, productsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productsData"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController._requestProducts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController", 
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

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.getProducts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController", 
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

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getAccountLimits", 
    "getCategories", 
    "getData", 
    "setAccountLimits", 
    "setCategories", 
    "stop"
  ], 
  "bases": [
    "gui.platform.products_fetcher.fetch_result.FetchResult"
  ]
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getAccountLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/wot_shop/fetch_result.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getCategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/wot_shop/fetch_result.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/wot_shop/fetch_result.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.setAccountLimits

- Kind: method
- Signature: (self, accountLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/wot_shop/fetch_result.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.setCategories

- Kind: method
- Signature: (self, categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categories"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/wot_shop/fetch_result.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/wot_shop/fetch_result.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController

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

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController._createDescriptors

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController", 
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

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController._fetchResultType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController"
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.getProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController", 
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

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WotShopGetStorefrontProductsCtx__storefront", 
    "getRequestType", 
    "getStorefront", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/wot_shop/contexts.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.getStorefront

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/wot_shop/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/wot_shop/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/wot_shop/contexts.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.controller._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.limitedQuantity (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.personalCount (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.personalLimit (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.purchaseAllowed (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor — INHERITS → gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor.code (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor — INHERITS → gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.categories (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.category (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.currencyName (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.discountPrice (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.entitlements (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.originalPrice (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.price (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.promotion (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.purchasable (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor — INHERITS → gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController._requestProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController — INHERITS → gui.platform.products_fetcher.controller.FetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getAccountLimits (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getCategories (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getData (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.setAccountLimits (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.setCategories (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult — INHERITS → gui.platform.products_fetcher.fetch_result.FetchResult (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController._fetchResultType (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController — INHERITS → gui.platform.products_fetcher.controller.ProductsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController — INHERITS → skeletons.gui.platform.product_fetch_controller.IWotShopFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.getRequestType (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.getStorefront (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.isCaching (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.wot_shop.controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:29Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 48 relationships.
