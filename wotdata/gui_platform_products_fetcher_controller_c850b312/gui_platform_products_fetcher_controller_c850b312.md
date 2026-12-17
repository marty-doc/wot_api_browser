# gui.platform.products_fetcher.controller runtime API

- Module: gui.platform.products_fetcher.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:24Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AsyncReturn", 
    "BigWorld", 
    "FetchController", 
    "FetchResult", 
    "IConnectionManager", 
    "IPlatformRequestController", 
    "IProductFetchController", 
    "IWebController", 
    "PlatformFetchProductListCtx", 
    "ProductDescriptor", 
    "ProductsDownloader", 
    "ProductsFetchController", 
    "Waiting", 
    "WebController", 
    "WebDownloader", 
    "_PlatformProductListParams", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "json", 
    "logging", 
    "partial", 
    "typing", 
    "wg_async"
  ]
}

### gui.platform.products_fetcher.controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.platform.products_fetcher.controller.FetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_connectionMgr", 
    "_fetchResultType", 
    "_onDisconnect", 
    "fini", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

### gui.platform.products_fetcher.controller.FetchController._fetchResultType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchController"
}

### gui.platform.products_fetcher.controller.FetchController._onDisconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.FetchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.FetchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.FetchResult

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

### gui.platform.products_fetcher.controller.FetchResult._FetchResult__onTTLTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult._clearTimeoutBwCbId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult._isStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult.getProductByID

- Kind: method
- Signature: (self, productID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult.isFailed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

### gui.platform.products_fetcher.controller.FetchResult.isFailedByTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

### gui.platform.products_fetcher.controller.FetchResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

### gui.platform.products_fetcher.controller.FetchResult.isProductsReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

### gui.platform.products_fetcher.controller.FetchResult.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult"
}

### gui.platform.products_fetcher.controller.FetchResult.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult.setFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult.setFailedByTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult.setProcessed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult.setProducts

- Kind: method
- Signature: (self, products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.FetchResult.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.FetchResult", 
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

### gui.platform.products_fetcher.controller.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IConnectionManager"
}

### gui.platform.products_fetcher.controller.IPlatformRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.controller.IPlatformRequestController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IPlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/controller.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IPlatformRequestController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IPlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/controller.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IProductFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getProducts", 
    "reset"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

### gui.platform.products_fetcher.controller.IProductFetchController.getProducts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IProductFetchController", 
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
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.controller.IProductFetchController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IProductFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/product_fetch_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### gui.platform.products_fetcher.controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.IWebController"
}

### gui.platform.products_fetcher.controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getParams", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.PlatformFetchProductListCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "STOREFRONT_NAMESPACE", 
    "_getFromMetadata", 
    "_getFromParams", 
    "_getImageURL", 
    "claimURL", 
    "description", 
    "destroy", 
    "extendData", 
    "isDescriptorFull", 
    "largeImageURL", 
    "mediumImageURL", 
    "metadata", 
    "name", 
    "productCode", 
    "productID", 
    "productUrl", 
    "shortDescription", 
    "smallImageURL"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.platform.products_fetcher.controller.ProductDescriptor._getFromMetadata

- Kind: method
- Signature: (self, valueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductDescriptor._getFromParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductDescriptor._getImageURL

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductDescriptor.claimURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductDescriptor.extendData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductDescriptor.isDescriptorFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.largeImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.mediumImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.productCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.productID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.productUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductDescriptor.smallImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductDescriptor"
}

### gui.platform.products_fetcher.controller.ProductsDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DOWNLOAD_WORKERS_LIMIT", 
    "_ProductsDownloader__destroyTimer", 
    "_ProductsDownloader__isDownloadQueueEmpty", 
    "_ProductsDownloader__onTimeoutTimer", 
    "_TIMEOUT", 
    "_onProductDownloaded", 
    "download", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__destroyTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__isDownloadQueueEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader"
}

### gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__onTimeoutTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductsDownloader._onProductDownloaded

- Kind: method
- Signature: (self, url, productData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "productData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductsDownloader.download

- Kind: method
- Signature: (self, products, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "products", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductsDownloader.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.ProductsFetchController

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

### gui.platform.products_fetcher.controller.ProductsFetchController._createDescriptors

- Kind: method
- Signature: (self, productsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController", 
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

### gui.platform.products_fetcher.controller.ProductsFetchController._requestProducts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController", 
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

### gui.platform.products_fetcher.controller.ProductsFetchController.getProducts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController", 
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

### gui.platform.products_fetcher.controller.ProductsFetchController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.ProductsFetchController", 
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

### gui.platform.products_fetcher.controller.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.controller.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_WebController__cleanDossiers", 
    "_WebController__onClanEnableChanged", 
    "_WebController__onClanInfoChanged", 
    "_WebController__onServerSettingChanged", 
    "_onClanCacheRead", 
    "_onClanMembersListChanged", 
    "_onProxyDataItemShowByDefault", 
    "changeState", 
    "clearClanCommonDataCache", 
    "compareStates", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getClanInfo", 
    "getLimits", 
    "getRequesterConfig", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "lobbyContext", 
    "login", 
    "onStateUpdated", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "simEnableClan", 
    "simEnableWGCG", 
    "simWGCGEnabled", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "gui.wgcg.subscriptions.WebListeners", 
    "skeletons.gui.web.IWebController"
  ]
}

### gui.platform.products_fetcher.controller.WebController._WebController__cleanDossiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController._WebController__onClanEnableChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController._WebController__onClanInfoChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController._WebController__onServerSettingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController._onClanCacheRead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController._onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController._onProxyDataItemShowByDefault

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.compareStates

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getAccessTokenData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.controller.WebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getRequesterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.WebController"
}

### gui.platform.products_fetcher.controller.WebController.login

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.controller.WebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.requestUsers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.controller.WebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.controller.WebController.simEnableClan

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.simEnableWGCG

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.simWGCGEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "logout"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/web_controller.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WebDownloader__onDownload", 
    "close", 
    "download", 
    "downloadLowPriority", 
    "setPause", 
    "stopped"
  ], 
  "bases": [
    "helpers.web.downloader.IDownloader"
  ]
}

### gui.platform.products_fetcher.controller.WebDownloader._WebDownloader__onDownload

- Kind: method
- Signature: (self, url, callback, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "url", 
      "callback", 
      "data", 
      "lastModified", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebDownloader.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebDownloader.download

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebDownloader.downloadLowPriority

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebDownloader.setPause

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.WebDownloader.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.controller.WebDownloader"
}

### gui.platform.products_fetcher.controller._PlatformProductListParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "additional_data", 
    "category", 
    "country", 
    "language", 
    "product_codes", 
    "response_fields", 
    "response_fields_profile", 
    "setCountry", 
    "setFields", 
    "storefront", 
    "wgid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.controller._PlatformProductListParams.setCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller._PlatformProductListParams", 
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

### gui.platform.products_fetcher.controller._PlatformProductListParams.setFields

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.controller._PlatformProductListParams", 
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

### gui.platform.products_fetcher.controller._logger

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

### gui.platform.products_fetcher.controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.controller.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.products_fetcher.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.products_fetcher.controller.FetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchController._onDisconnect (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchController — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.FetchController._fetchResultType (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult._FetchResult__onTTLTimer (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult._clearTimeoutBwCbId (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult._isStatus (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult.getProductByID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult.reset (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult.setFailed (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult.setFailedByTimeout (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult.setProcessed (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult.setProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.controller.FetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.FetchResult.isFailed (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.FetchResult.isFailedByTimeout (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.FetchResult.isProcessed (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.FetchResult.isProductsReady (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.FetchResult.isUndefined (Runtime property descriptor)
- gui.platform.products_fetcher.controller.FetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IConnectionManager.url (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.IPlatformRequestController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IPlatformRequestController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IPlatformRequestController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IPlatformRequestController.init (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IPlatformRequestController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.IProductFetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IProductFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IProductFetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IProductFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IProductFetchController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.addListener (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.changeState (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.getLimits (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.getStateID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.init (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.invalidate (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.isAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.isEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.login (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.removeListener (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.requestUsers (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.sendRequest (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.start (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.stop (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.controller.IWebController — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.IWebController.isStarted (Runtime property descriptor)
- gui.platform.products_fetcher.controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx — DECLARES_METHOD → gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.getParams (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx — DECLARES_METHOD → gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.getRequestType (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx — DECLARES_METHOD → gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx — DECLARES_METHOD → gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isCaching (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx — DECLARES_METHOD → gui.platform.products_fetcher.controller.PlatformFetchProductListCtx.isClanSyncRequired (Runtime class dictionary)
- gui.platform.products_fetcher.controller.PlatformFetchProductListCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductDescriptor._getFromMetadata (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductDescriptor._getFromParams (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductDescriptor._getImageURL (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductDescriptor.destroy (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductDescriptor.extendData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.claimURL (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.isDescriptorFull (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.largeImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.mediumImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.name (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.productUrl (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.shortDescription (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductDescriptor.smallImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductDescriptor — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.platform.products_fetcher.controller.ProductsDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__destroyTimer (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__onTimeoutTimer (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsDownloader._onProductDownloaded (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsDownloader.download (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsDownloader.stop (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsDownloader — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.ProductsDownloader._ProductsDownloader__isDownloadQueueEmpty (Runtime property descriptor)
- gui.platform.products_fetcher.controller.ProductsDownloader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsFetchController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsFetchController._requestProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.controller.ProductsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.controller.ProductsFetchController — INHERITS → gui.platform.products_fetcher.controller.FetchController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.ProductsFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.cancelCallback (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.close (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.getWaiting (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.getWaitingView (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.hide (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.isOpened (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.isResumeLocked (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.isSuspended (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.isVisible (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.resume (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.rollback (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.show (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.snapshort (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — DECLARES_METHOD → gui.platform.products_fetcher.controller.Waiting.suspend (Runtime class dictionary)
- gui.platform.products_fetcher.controller.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController._WebController__cleanDossiers (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController._WebController__onClanEnableChanged (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController._WebController__onClanInfoChanged (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController._WebController__onServerSettingChanged (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController._onClanCacheRead (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController._onClanMembersListChanged (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController._onProxyDataItemShowByDefault (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.changeState (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.compareStates (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getAccountProfile (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getClanCommonData (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getClanDbID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getClanDossier (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getClanInfo (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getLimits (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getRequesterConfig (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getStateID (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.getWebRequester (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.init (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.invalidate (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.isAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.isEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.isLoggedOn (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.login (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.onStateUpdated (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.requestUsers (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.resyncLogin (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.sendRequest (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.simEnableClan (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.simEnableWGCG (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.simWGCGEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.start (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.stop (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebController — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.WebController.isStarted (Runtime property descriptor)
- gui.platform.products_fetcher.controller.WebController — INHERITS → gui.wgcg.subscriptions.WebListeners (Runtime class __bases__)
- gui.platform.products_fetcher.controller.WebController — INHERITS → skeletons.gui.web.IWebController (Runtime class __bases__)
- gui.platform.products_fetcher.controller.WebDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebDownloader._WebDownloader__onDownload (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebDownloader.close (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebDownloader.download (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebDownloader.downloadLowPriority (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader — DECLARES_METHOD → gui.platform.products_fetcher.controller.WebDownloader.setPause (Runtime class dictionary)
- gui.platform.products_fetcher.controller.WebDownloader — DECLARES_PROPERTY → gui.platform.products_fetcher.controller.WebDownloader.stopped (Runtime property descriptor)
- gui.platform.products_fetcher.controller.WebDownloader — INHERITS → helpers.web.downloader.IDownloader (Runtime class __bases__)
- gui.platform.products_fetcher.controller._PlatformProductListParams — DECLARES_METHOD → gui.platform.products_fetcher.controller._PlatformProductListParams.setCountry (Runtime class dictionary)
- gui.platform.products_fetcher.controller._PlatformProductListParams — DECLARES_METHOD → gui.platform.products_fetcher.controller._PlatformProductListParams.setFields (Runtime class dictionary)
- gui.platform.products_fetcher.controller._PlatformProductListParams — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.platform.products_fetcher.controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.products_fetcher.controller — IMPORTS → json (Runtime module namespace reference)
- gui.platform.products_fetcher.controller — IMPORTS → logging (Runtime module namespace reference)
- gui.platform.products_fetcher.controller — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.products_fetcher.controller — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:24Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 192 relationships.
