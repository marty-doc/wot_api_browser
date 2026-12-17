# gui.platform.products_fetcher.wot_shop.fetch_result runtime API

- Module: gui.platform.products_fetcher.wot_shop.fetch_result
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:32Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.wot_shop.fetch_result

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FetchResult", 
    "ResponseData", 
    "ResponseStatus", 
    "WotShopFetchResult", 
    "namedtuple"
  ]
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_CACHE_TTL", 
    "_FetchResult__onTTLTimer", 
    "_clearTimeoutBwCbId", 
    "_isStatus", 
    "getProductByID", 
    "getProducts", 
    "isFailed", 
    "isFailedByTimeout", 
    "isProcessed", 
    "isProductsReady", 
    "isUndefined", 
    "reset", 
    "setFailed", 
    "setFailedByTimeout", 
    "setProcessed", 
    "setProducts", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult._FetchResult__onTTLTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult._clearTimeoutBwCbId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult._isStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.getProductByID

- Kind: method
- Signature: (self, productID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isFailed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isFailedByTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isProductsReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.setFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.setFailedByTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.setProcessed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.setProducts

- Kind: method
- Signature: (self, products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "products"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/fetch_result.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ResponseData(status, products, accountLimits, categories)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accountLimits", 
    "categories", 
    "products", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ResponseData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ResponseData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData.accountLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData.categories

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData.products

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData"
}

### gui.platform.products_fetcher.wot_shop.fetch_result.ResponseStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FAILED", 
    "FAILED_BY_TIMEOUT", 
    "PROCESSED", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult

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

### gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.getAccountLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.getCategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.setAccountLimits

- Kind: method
- Signature: (self, accountLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.setCategories

- Kind: method
- Signature: (self, categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult", 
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

### gui.platform.products_fetcher.wot_shop.fetch_result.namedtuple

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

- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult._FetchResult__onTTLTimer (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult._clearTimeoutBwCbId (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult._isStatus (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.getProductByID (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.reset (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.setFailed (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.setFailedByTimeout (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.setProcessed (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.setProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isFailed (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isFailedByTimeout (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isProcessed (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isProductsReady (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult.isUndefined (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.FetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData._asdict (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData._make (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData._replace (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData.accountLimits (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData.categories (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData.products (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData — DECLARES_PROPERTY → gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData.status (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.fetch_result.ResponseStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.getAccountLimits (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.getCategories (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.getData (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.setAccountLimits (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.setCategories (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.fetch_result.WotShopFetchResult — INHERITS → gui.platform.products_fetcher.fetch_result.FetchResult (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:32Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 33 relationships.
