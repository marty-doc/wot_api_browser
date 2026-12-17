# gui.platform.product_purchase runtime API

- Module: gui.platform.product_purchase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:22Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.platform.product_purchase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IWotShopPurchaseController", 
    "WotShopPurchaseController", 
    "getProductPurchaseControllers", 
    "typing", 
    "wot_shop_purchase_controller"
  ]
}

### gui.platform.product_purchase.IWotShopPurchaseController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "purchaseProduct"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.product_purchase.IWotShopPurchaseController.purchaseProduct

- Kind: method
- Signature: (self, storefront, productCode, productPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.IWotShopPurchaseController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "storefront", 
      "productCode", 
      "productPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/product_purchase_controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.product_purchase.WotShopPurchaseController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_WotShopPurchaseController__purchaseProduct", 
    "_WotShopPurchaseController__webCtrl", 
    "purchaseProduct"
  ], 
  "bases": [
    "skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController"
  ]
}

### gui.platform.product_purchase.WotShopPurchaseController._WotShopPurchaseController__purchaseProduct

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.WotShopPurchaseController", 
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

### gui.platform.product_purchase.WotShopPurchaseController.purchaseProduct

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.product_purchase.WotShopPurchaseController", 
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

### gui.platform.product_purchase.getProductPurchaseControllers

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
    "filename": "scripts/client/gui/platform/product_purchase/__init__.py", 
    "first_line": 12, 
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

- gui.platform.product_purchase.IWotShopPurchaseController — DECLARES_METHOD → gui.platform.product_purchase.IWotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.IWotShopPurchaseController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.product_purchase.WotShopPurchaseController — DECLARES_METHOD → gui.platform.product_purchase.WotShopPurchaseController._WotShopPurchaseController__purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.WotShopPurchaseController — DECLARES_METHOD → gui.platform.product_purchase.WotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.WotShopPurchaseController — INHERITS → skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController (Runtime class __bases__)
- gui.platform.product_purchase — IMPORTS → gui.platform.product_purchase.wot_shop_purchase_controller (Runtime module namespace reference)
- gui.platform.product_purchase — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:22Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
