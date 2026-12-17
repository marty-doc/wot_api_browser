# skeletons.gui.platform.product_purchase_controller runtime API

- Module: skeletons.gui.platform.product_purchase_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:29Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### skeletons.gui.platform.product_purchase_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IWotShopPurchaseController", 
    "WotShopPrice", 
    "absolute_import", 
    "namedtuple"
  ]
}

### skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController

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

### skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController.purchaseProduct

- Kind: method
- Signature: (self, storefront, productCode, productPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController", 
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

### skeletons.gui.platform.product_purchase_controller.WotShopPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WotShopPrice(currency, value)

Attributes JSON:
{
  "attribute_count": 6, 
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

### skeletons.gui.platform.product_purchase_controller.WotShopPrice._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WotShopPrice object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WotShopPrice object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice.currency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice"
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice"
}

### skeletons.gui.platform.product_purchase_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController — DECLARES_METHOD → skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice — DECLARES_METHOD → skeletons.gui.platform.product_purchase_controller.WotShopPrice._asdict (Runtime class dictionary)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice — DECLARES_METHOD → skeletons.gui.platform.product_purchase_controller.WotShopPrice._make (Runtime class dictionary)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice — DECLARES_METHOD → skeletons.gui.platform.product_purchase_controller.WotShopPrice._replace (Runtime class dictionary)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice — DECLARES_PROPERTY → skeletons.gui.platform.product_purchase_controller.WotShopPrice.currency (Runtime property descriptor)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice — DECLARES_PROPERTY → skeletons.gui.platform.product_purchase_controller.WotShopPrice.value (Runtime property descriptor)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:29Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
