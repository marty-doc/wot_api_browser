# gui.platform.products_fetcher.user_subscriptions.controller runtime API

- Module: gui.platform.products_fetcher.user_subscriptions.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:27Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.user_subscriptions.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION


Module takes care of player subscriptions from platform.

Users can buy two types types of subscriptions. One from Steam, one from platform.

Our workflow with this subscriptions is:
1. if player has payed wot+, we will download from platform list of his subscriptions.
2. we will create a list of his subscriptions as list of UserSubscriptions
   in UserSubscriptionsFetchController._fetchResult.products.
2. we will set the state of subscription - active, cancelled.

Subscriptions are updated during lobby/hangar load. Cache is set to 5 minutes.


Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AsyncReturn", 
    "FetchResult", 
    "IConnectionManager", 
    "IUserSubscriptionsFetchController", 
    "IWebController", 
    "IWotPlusController", 
    "PlatformGetUserSubscriptionsCtx", 
    "PlatformGetUserSubscriptionsParams", 
    "SubscriptionStatus", 
    "UserSubscription", 
    "UserSubscriptionFetchResult", 
    "UserSubscriptionsFetchController", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "listvalues", 
    "logging", 
    "partial", 
    "typing", 
    "wg_async"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.controller.AsyncReturn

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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult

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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._FetchResult__onTTLTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._clearTimeoutBwCbId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._isStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.getProductByID

- Kind: method
- Signature: (self, productID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isFailed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isFailedByTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isProductsReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult"
}

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setFailedByTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setProcessed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setProducts

- Kind: method
- Signature: (self, products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.FetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager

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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IUserSubscriptionsFetchController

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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController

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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController"
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWebController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx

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

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/contexts.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.controller.SubscriptionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "GDPR_SUSPENDED", 
    "INACTIVE", 
    "NEW", 
    "NEXT_PAYMENT_UNAVAILABLE", 
    "WAITING_FOR_PURCHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "billingPeriod", 
    "loadFromData", 
    "nextBillingTime", 
    "platform", 
    "productCode", 
    "status", 
    "subscriptionId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription.loadFromData

- Kind: method
- Signature: (self, subscriptionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscriptionData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/user_subscriptions/user_subscription.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult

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

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController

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

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController._requestSubscriptions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.getSubscriptions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController", 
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

### gui.platform.products_fetcher.user_subscriptions.controller._logger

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

### gui.platform.products_fetcher.user_subscriptions.controller.adisp_process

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

### gui.platform.products_fetcher.user_subscriptions.controller.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.user_subscriptions.controller.partial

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

- gui.platform.products_fetcher.user_subscriptions.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._FetchResult__onTTLTimer (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._clearTimeoutBwCbId (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult._isStatus (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.getProductByID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.reset (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setFailed (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setFailedByTimeout (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setProcessed (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.setProducts (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isFailed (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isFailedByTimeout (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isProcessed (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isProductsReady (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.FetchResult.isUndefined (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.FetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager.url (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.IUserSubscriptionsFetchController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.addListener (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.changeState (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getLimits (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getStateID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.init (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.invalidate (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.login (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.removeListener (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.requestUsers (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.sendRequest (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.start (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.stop (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — DECLARES_PROPERTY → gui.platform.products_fetcher.user_subscriptions.controller.IWebController.isStarted (Runtime property descriptor)
- gui.platform.products_fetcher.user_subscriptions.controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getState (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getTier (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.getParams (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.getRequestType (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isCaching (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.PlatformGetUserSubscriptionsParams — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.SubscriptionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionFetchResult — INHERITS → gui.platform.products_fetcher.fetch_result.FetchResult (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController._requestSubscriptions (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.getSubscriptions (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscriptionsFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription.loadFromData (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.controller.UserSubscription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.user_subscriptions.controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.products_fetcher.user_subscriptions.controller — IMPORTS → logging (Runtime module namespace reference)
- gui.platform.products_fetcher.user_subscriptions.controller — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.products_fetcher.user_subscriptions.controller — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:27Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 135 relationships.
