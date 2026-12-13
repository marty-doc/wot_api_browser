# gui.entitlements.entitlements_controller runtime API

- Module: gui.entitlements.entitlements_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:23Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### gui.entitlements.entitlements_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AgateEntitlementsModel", 
    "AsyncReturn", 
    "ENTITLEMENTS", 
    "EntitlementsController", 
    "Event", 
    "IEntitlementsController", 
    "IWebController", 
    "InventoryEntitlementsCtx", 
    "WebControllerStates", 
    "_logger", 
    "adisp_process", 
    "await_callback", 
    "dependency", 
    "iterConsumers", 
    "logging", 
    "nextTick", 
    "wg_async"
  ]
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_AgateEntitlementsModel__balance", 
    "_AgateEntitlementsModel__getDictFromResponseList", 
    "_AgateEntitlementsModel__onHoldConsumed", 
    "_AgateEntitlementsModel__onHoldGranted", 
    "_AgateEntitlementsModel__parseResponseData", 
    "_AgateEntitlementsModel__updateData", 
    "clear", 
    "getBalanceEntitlement", 
    "getBalanceEntitlements", 
    "getHoldConsumedEntitlement", 
    "getHoldConsumedEntitlements", 
    "getHoldGrantedEntitlement", 
    "getHoldGrantedEntitlements", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__getDictFromResponseList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__parseResponseData

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__updateData

- Kind: method
- Signature: (self, old, new, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getBalanceEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getBalanceEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldConsumedEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldConsumedEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldGrantedEntitlement

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldGrantedEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AgateEntitlementsModel.update

- Kind: method
- Signature: (self, requestCodes, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.AgateEntitlementsModel"
}

### gui.entitlements.entitlements_controller.AsyncReturn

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

### gui.entitlements.entitlements_controller.EntitlementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_EntitlementsController__cache", 
    "_EntitlementsController__cacheWaitSync", 
    "_EntitlementsController__lastFailedEntitlements", 
    "_EntitlementsController__onResponse", 
    "_EntitlementsController__sendRequest", 
    "_EntitlementsController__webController", 
    "fini", 
    "forceUpdateCache", 
    "getBalanceEntitlementFromCache", 
    "getConsumedEntitlementFromCache", 
    "getGrantedEntitlementFromCache", 
    "isCacheInited", 
    "isCodesWasFailedInLastRequest", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "updateCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IEntitlementsController"
  ]
}

### gui.entitlements.entitlements_controller.EntitlementsController._EntitlementsController__onResponse

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController._EntitlementsController__sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.forceUpdateCache

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.getBalanceEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.getConsumedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.getGrantedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.isCacheInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.isCodesWasFailedInLastRequest

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.EntitlementsController.updateCache

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.EntitlementsController"
}

### gui.entitlements.entitlements_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.entitlements.entitlements_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.Event"
}

### gui.entitlements.entitlements_controller.IEntitlementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "forceUpdateCache", 
    "getBalanceEntitlementFromCache", 
    "getConsumedEntitlementFromCache", 
    "getGrantedEntitlementFromCache", 
    "isCacheInited", 
    "isCodesWasFailedInLastRequest", 
    "onCacheUpdated", 
    "updateCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.entitlements.entitlements_controller.IEntitlementsController.forceUpdateCache

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

### gui.entitlements.entitlements_controller.IEntitlementsController.getBalanceEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

### gui.entitlements.entitlements_controller.IEntitlementsController.getConsumedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

### gui.entitlements.entitlements_controller.IEntitlementsController.getGrantedEntitlementFromCache

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

### gui.entitlements.entitlements_controller.IEntitlementsController.isCacheInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

### gui.entitlements.entitlements_controller.IEntitlementsController.isCodesWasFailedInLastRequest

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

### gui.entitlements.entitlements_controller.IEntitlementsController.updateCache

- Kind: method
- Signature: (self, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IEntitlementsController"
}

### gui.entitlements.entitlements_controller.IWebController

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

### gui.entitlements.entitlements_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.IWebController"
}

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_InventoryEntitlementsCtx__entitlementCodes", 
    "getEntitlementCodes", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.getEntitlementCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

### gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_controller.InventoryEntitlementsCtx"
}

### gui.entitlements.entitlements_controller.WebControllerStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_AVAILABLE", 
    "STATE_DISABLED", 
    "STATE_NOT_DEFINED", 
    "STATE_ROAMING", 
    "STATE_UNAVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.entitlements.entitlements_controller._logger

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

### gui.entitlements.entitlements_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.entitlements.entitlements_controller.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.entitlements.entitlements_controller.iterConsumers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.entitlements.entitlements_controller.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.entitlements.entitlements_controller.wg_async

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

- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__getDictFromResponseList (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__parseResponseData (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel._AgateEntitlementsModel__updateData (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel.clear (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel.getBalanceEntitlement (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel.getBalanceEntitlements (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldConsumedEntitlement (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldConsumedEntitlements (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldGrantedEntitlement (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel.getHoldGrantedEntitlements (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — DECLARES_METHOD → gui.entitlements.entitlements_controller.AgateEntitlementsModel.update (Runtime class dictionary)
- gui.entitlements.entitlements_controller.AgateEntitlementsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController._EntitlementsController__onResponse (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController._EntitlementsController__sendRequest (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.fini (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.forceUpdateCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.getBalanceEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.getConsumedEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.getGrantedEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.isCacheInited (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.isCodesWasFailedInLastRequest (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.onDisconnected (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.onLobbyInited (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.EntitlementsController.updateCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.EntitlementsController — INHERITS → skeletons.gui.game_control.IEntitlementsController (Runtime class __bases__)
- gui.entitlements.entitlements_controller.Event — DECLARES_METHOD → gui.entitlements.entitlements_controller.Event.clear (Runtime class dictionary)
- gui.entitlements.entitlements_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.entitlements.entitlements_controller.IEntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IEntitlementsController.forceUpdateCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IEntitlementsController.getBalanceEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IEntitlementsController.getConsumedEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IEntitlementsController.getGrantedEntitlementFromCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IEntitlementsController.isCacheInited (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IEntitlementsController.isCodesWasFailedInLastRequest (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IEntitlementsController.updateCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IEntitlementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.addListener (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.changeState (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.fini (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.getLimits (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.getStateID (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.init (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.invalidate (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.login (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.removeListener (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.start (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.stop (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.entitlements_controller.IWebController — DECLARES_PROPERTY → gui.entitlements.entitlements_controller.IWebController.isStarted (Runtime property descriptor)
- gui.entitlements.entitlements_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.getEntitlementCodes (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.getRequestType (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isCaching (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_controller.InventoryEntitlementsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.entitlements.entitlements_controller.InventoryEntitlementsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.entitlements.entitlements_controller.WebControllerStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.entitlements.entitlements_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.entitlements.entitlements_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.entitlements.entitlements_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:23Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 75 relationships.
