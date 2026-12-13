# gui.gift_system.requesters.state_requester runtime API

- Module: gui.gift_system.requesters.state_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:22Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.gift_system.requesters.state_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "GiftSystemBaseRequester", 
    "GiftSystemStateCtx", 
    "GiftSystemWebStateRequester", 
    "IWebController", 
    "ONE_MINUTE", 
    "_WGCG_AVAILABILITY", 
    "_WGGG_AVAILABILITY", 
    "adisp_async", 
    "adisp_process", 
    "dependency"
  ]
}

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_GiftSystemBaseRequester__callbackID", 
    "_GiftSystemBaseRequester__invoke", 
    "_GiftSystemBaseRequester__isProcessing", 
    "_GiftSystemBaseRequester__readyCallback", 
    "_GiftSystemBaseRequester__reqEventIds", 
    "_doExternalRequest", 
    "_getInvokeDelay", 
    "destroy", 
    "isProcessing", 
    "request", 
    "stop"
  ], 
  "bases": [
    "gui.gift_system.requesters.base_requester.IGiftSystemRequester"
  ]
}

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._GiftSystemBaseRequester__invoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._doExternalRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._getInvokeDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.isProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.request

- Kind: method
- Signature: (self, eventIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

### gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemBaseRequester"
}

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getReqEventIds", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getReqEventIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

### gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemStateCtx"
}

### gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_GiftSystemWebStateRequester__webController", 
    "_doExternalRequest", 
    "_getInvokeDelay"
  ], 
  "bases": [
    "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
  ]
}

### gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester._doExternalRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester"
}

### gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester._getInvokeDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester"
}

### gui.gift_system.requesters.state_requester.IWebController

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

### gui.gift_system.requesters.state_requester.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.state_requester.IWebController"
}

### gui.gift_system.requesters.state_requester.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.gift_system.requesters.state_requester._WGCG_AVAILABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.gift_system.requesters.state_requester._WGGG_AVAILABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.gift_system.requesters.state_requester.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.gift_system.requesters.state_requester.adisp_process

- Kind: function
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

- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._GiftSystemBaseRequester__invoke (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._doExternalRequest (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemBaseRequester._getInvokeDelay (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.destroy (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.isProcessing (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.request (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemBaseRequester.stop (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemBaseRequester — INHERITS → gui.gift_system.requesters.base_requester.IGiftSystemRequester (Runtime class __bases__)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getDataObj (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getDefDataObj (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getReqEventIds (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemStateCtx.getRequestType (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isCaching (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemStateCtx.isClanSyncRequired (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemStateCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester._doExternalRequest (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester — DECLARES_METHOD → gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester._getInvokeDelay (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.GiftSystemWebStateRequester — INHERITS → gui.gift_system.requesters.base_requester.GiftSystemBaseRequester (Runtime class __bases__)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.addListener (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.changeState (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.fini (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.getAccountProfile (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.getClanCommonData (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.getClanDbID (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.getClanDossier (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.getLimits (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.getStateID (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.getWebRequester (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.init (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.invalidate (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.isAvailable (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.isEnabled (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.isLoggedOn (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.login (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.onStateUpdated (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.removeListener (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.requestUsers (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.resyncLogin (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.sendRequest (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.start (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.stop (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_METHOD → gui.gift_system.requesters.state_requester.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.gift_system.requesters.state_requester.IWebController — DECLARES_PROPERTY → gui.gift_system.requesters.state_requester.IWebController.isStarted (Runtime property descriptor)
- gui.gift_system.requesters.state_requester.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.requesters.state_requester — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:50Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 48 relationships.
