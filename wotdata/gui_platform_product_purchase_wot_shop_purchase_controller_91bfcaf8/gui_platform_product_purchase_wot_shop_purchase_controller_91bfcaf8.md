# gui.platform.product_purchase.wot_shop_purchase_controller runtime API

- Module: gui.platform.product_purchase.wot_shop_purchase_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:37Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.platform.product_purchase.wot_shop_purchase_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AsyncReturn", 
    "IWebController", 
    "IWotShopPurchaseController", 
    "WotShopPrice", 
    "WotShopPurchaseController", 
    "WotShopPurchaseStorefrontProductCtx", 
    "_logger", 
    "adisp_process", 
    "await_callback", 
    "dependency", 
    "logging", 
    "partial", 
    "wg_async"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.AsyncReturn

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

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController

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

### gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController.purchaseProduct

- Kind: method
- Signature: (self, storefront, productCode, productPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WotShopPrice(currency, value)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currency", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WotShopPrice object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WotShopPrice object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice.currency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WotShopPurchaseController__purchaseProduct", 
    "_WotShopPurchaseController__webCtrl", 
    "purchaseProduct"
  ], 
  "bases": [
    "skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController._WotShopPurchaseController__purchaseProduct

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController.purchaseProduct

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_WotShopPurchaseStorefrontProductCtx__expectedPrice", 
    "_WotShopPurchaseStorefrontProductCtx__productCode", 
    "_WotShopPurchaseStorefrontProductCtx__storefront", 
    "getExpectedPrice", 
    "getProductCode", 
    "getRequestType", 
    "getStorefront", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getExpectedPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getProductCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getStorefront

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller._logger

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

### gui.platform.product_purchase.wot_shop_purchase_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.platform.product_purchase.wot_shop_purchase_controller.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.platform.product_purchase.wot_shop_purchase_controller.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.wg_async

- Kind: function
- Signature: (func)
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

- gui.platform.product_purchase.wot_shop_purchase_controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.addListener (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.changeState (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.fini (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getLimits (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getStateID (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.init (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.invalidate (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.login (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.removeListener (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.start (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.stop (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — DECLARES_PROPERTY → gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isStarted (Runtime property descriptor)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._asdict (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._make (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._replace (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice — DECLARES_PROPERTY → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice.currency (Runtime property descriptor)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice — DECLARES_PROPERTY → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice.value (Runtime property descriptor)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController._WotShopPurchaseController__purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController — INHERITS → skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getExpectedPrice (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getProductCode (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getRequestType (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getStorefront (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.isCaching (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx — DECLARES_METHOD → gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.isClanSyncRequired (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.product_purchase.wot_shop_purchase_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.product_purchase.wot_shop_purchase_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:37Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 51 relationships.
