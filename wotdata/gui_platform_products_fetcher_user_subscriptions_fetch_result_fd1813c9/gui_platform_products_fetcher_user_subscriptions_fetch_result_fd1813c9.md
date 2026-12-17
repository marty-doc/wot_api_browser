# gui.platform.products_fetcher.user_subscriptions.fetch_result runtime API

- Module: gui.platform.products_fetcher.user_subscriptions.fetch_result
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:28Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.user_subscriptions.fetch_result

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FetchResult", 
    "ResponseStatus", 
    "UserSubscriptionFetchResult"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult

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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult._FetchResult__onTTLTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult._clearTimeoutBwCbId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult._isStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.getProductByID

- Kind: method
- Signature: (self, productID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isFailed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isFailedByTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isProductsReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.setFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.setFailedByTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.setProcessed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.setProducts

- Kind: method
- Signature: (self, products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.ResponseStatus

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

### gui.platform.products_fetcher.user_subscriptions.fetch_result.UserSubscriptionFetchResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CACHE_TTL", 
    "stop"
  ], 
  "bases": [
    "gui.platform.products_fetcher.fetch_result.FetchResult"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.fetch_result.UserSubscriptionFetchResult.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.fetch_result.UserSubscriptionFetchResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/user_subscriptions/fetch_result.py", 
    "first_line": 7, 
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

- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult._FetchResult__onTTLTimer (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult._clearTimeoutBwCbId (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult._isStatus (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.getProductByID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.reset (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.setFailed (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.setFailedByTimeout (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.setProcessed (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.setProducts (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isFailed (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isFailedByTimeout (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isProcessed (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isProductsReady (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult.isUndefined (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.FetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.ResponseStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.UserSubscriptionFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.fetch_result.UserSubscriptionFetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.fetch_result.UserSubscriptionFetchResult — INHERITS → gui.platform.products_fetcher.fetch_result.FetchResult (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:28Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
