# gui.wgcg.factory runtime API

- Module: gui.wgcg.factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:02Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.wgcg.factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "FakeWebFactory", 
    "TOKEN_TYPE", 
    "TokenRequester", 
    "WebFactory", 
    "WebRequester", 
    "WgcgRequester", 
    "WgcgRequestsController", 
    "_WebFactory", 
    "_Wgcg", 
    "_webUrlFetcher", 
    "g_webFactory", 
    "getTokenRequester"
  ]
}

### gui.wgcg.factory.FakeWebFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "createTokenRequester", 
    "createWebRequester", 
    "createWgcgRequester", 
    "createWgcgRequestsController"
  ], 
  "bases": [
    "gui.wgcg.factory._WebFactory"
  ]
}

### gui.wgcg.factory.FakeWebFactory.createTokenRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.FakeWebFactory"
}

### gui.wgcg.factory.FakeWebFactory.createWebRequester

- Kind: method
- Signature: (self, settings, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.FakeWebFactory"
}

### gui.wgcg.factory.FakeWebFactory.createWgcgRequester

- Kind: method
- Signature: (self, webRequester)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.FakeWebFactory"
}

### gui.wgcg.factory.FakeWebFactory.createWgcgRequestsController

- Kind: method
- Signature: (self, webCtrl, clanRequester)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.FakeWebFactory"
}

### gui.wgcg.factory.TOKEN_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COOLDOWNS", 
    "SERVICE_NAMES", 
    "WGNI", 
    "WGNI_JWT", 
    "WOTB", 
    "WOTG", 
    "XMPPCS"
  ], 
  "bases": []
}

### gui.wgcg.factory.TokenRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_TokenRequester__clearTimeoutCb", 
    "_TokenRequester__idsGen", 
    "_TokenRequester__onTimeout", 
    "_getRequester", 
    "_loadTimeout", 
    "_onTokenReceived", 
    "canAllowRequest", 
    "clear", 
    "getReqCoolDown", 
    "isInProcess", 
    "lastResponseDelta", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.factory.TokenRequester._TokenRequester__clearTimeoutCb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester._TokenRequester__onTimeout

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester._getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester._loadTimeout

- Kind: method
- Signature: (self, requestID, tokenType, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester._onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester.canAllowRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester.getReqCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester.isInProcess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester.lastResponseDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.TokenRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.TokenRequester"
}

### gui.wgcg.factory.WebFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "createTokenRequester", 
    "createWebRequester", 
    "createWgcgRequester", 
    "createWgcgRequestsController"
  ], 
  "bases": [
    "gui.wgcg.factory._WebFactory"
  ]
}

### gui.wgcg.factory.WebFactory.createTokenRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WebFactory"
}

### gui.wgcg.factory.WebFactory.createWebRequester

- Kind: method
- Signature: (self, settings, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WebFactory"
}

### gui.wgcg.factory.WebFactory.createWgcgRequester

- Kind: method
- Signature: (self, webRequester)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WebFactory"
}

### gui.wgcg.factory.WebFactory.createWgcgRequestsController

- Kind: method
- Signature: (self, webCtrl, clanRequester)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WebFactory"
}

### gui.wgcg.factory.WebRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "agate", 
    "available_data_sources", 
    "clan_supply", 
    "clans", 
    "craftmachine", 
    "create_requester", 
    "exporter", 
    "friends", 
    "get_alive_status", 
    "gifts", 
    "global_map", 
    "loadouts_assistant", 
    "login", 
    "logout", 
    "mapbox", 
    "promo_screens", 
    "ratings", 
    "rblb", 
    "server_replays", 
    "spa", 
    "strongholds", 
    "tournaments", 
    "uilogging", 
    "w2gt", 
    "wgelen", 
    "wgrms", 
    "wgsh", 
    "wot_shop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.factory.WebRequester.create_requester

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WebRequester"
}

### gui.wgcg.factory.WebRequester.get_alive_status

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WebRequester"
}

### gui.wgcg.factory.WebRequester.login

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WebRequester"
}

### gui.wgcg.factory.WebRequester.logout

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WebRequester"
}

### gui.wgcg.factory.WgcgRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_doCall", 
    "_getSenderMethod", 
    "doRequestEx"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
  ]
}

### gui.wgcg.factory.WgcgRequester._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WgcgRequester"
}

### gui.wgcg.factory.WgcgRequester._getSenderMethod

- Kind: method
- Signature: (self, sender, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WgcgRequester"
}

### gui.wgcg.factory.WgcgRequester.doRequestEx

- Kind: method
- Signature: (self, ctx, callback, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WgcgRequester"
}

### gui.wgcg.factory.WgcgRequestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

### gui.wgcg.factory.WgcgRequestsController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WgcgRequestsController"
}

### gui.wgcg.factory.WgcgRequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WgcgRequestsController"
}

### gui.wgcg.factory.WgcgRequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory.WgcgRequestsController"
}

### gui.wgcg.factory._WebFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "createTokenRequester", 
    "createWebRequester", 
    "createWgcgRequester", 
    "createWgcgRequestsController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.factory._WebFactory.createTokenRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._WebFactory"
}

### gui.wgcg.factory._WebFactory.createWebRequester

- Kind: method
- Signature: (self, settings, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._WebFactory"
}

### gui.wgcg.factory._WebFactory.createWgcgRequester

- Kind: method
- Signature: (self, webRequester)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._WebFactory"
}

### gui.wgcg.factory._WebFactory.createWgcgRequestsController

- Kind: method
- Signature: (self, webCtrl, clanRequester)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._WebFactory"
}

### gui.wgcg.factory._Wgcg

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "defaults", 
    "getAccessorType", 
    "getGateUrl", 
    "getLoginOnStart", 
    "isEnabled", 
    "isJwtEnabled"
  ], 
  "bases": [
    "helpers.server_settings._Wgcg"
  ]
}

### gui.wgcg.factory._Wgcg.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

### gui.wgcg.factory._Wgcg.getAccessorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

### gui.wgcg.factory._Wgcg.getGateUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

### gui.wgcg.factory._Wgcg.getLoginOnStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

### gui.wgcg.factory._Wgcg.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

### gui.wgcg.factory._Wgcg.isJwtEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.factory._Wgcg"
}

### gui.wgcg.factory._webUrlFetcher

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgcg.factory.g_webFactory

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.wgcg.factory.WebFactory"
}

### gui.wgcg.factory.getTokenRequester

- Kind: function
- Signature: (tokenType)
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

- gui.wgcg.factory.FakeWebFactory — DECLARES_METHOD → gui.wgcg.factory.FakeWebFactory.createTokenRequester (Runtime class dictionary)
- gui.wgcg.factory.FakeWebFactory — DECLARES_METHOD → gui.wgcg.factory.FakeWebFactory.createWebRequester (Runtime class dictionary)
- gui.wgcg.factory.FakeWebFactory — DECLARES_METHOD → gui.wgcg.factory.FakeWebFactory.createWgcgRequester (Runtime class dictionary)
- gui.wgcg.factory.FakeWebFactory — DECLARES_METHOD → gui.wgcg.factory.FakeWebFactory.createWgcgRequestsController (Runtime class dictionary)
- gui.wgcg.factory.FakeWebFactory — INHERITS → gui.wgcg.factory._WebFactory (Runtime class __bases__)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester._TokenRequester__clearTimeoutCb (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester._TokenRequester__onTimeout (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester._getRequester (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester._loadTimeout (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester._onTokenReceived (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester.canAllowRequest (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester.clear (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester.getReqCoolDown (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester.isInProcess (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester.lastResponseDelta (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — DECLARES_METHOD → gui.wgcg.factory.TokenRequester.request (Runtime class dictionary)
- gui.wgcg.factory.TokenRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.factory.WebFactory — DECLARES_METHOD → gui.wgcg.factory.WebFactory.createTokenRequester (Runtime class dictionary)
- gui.wgcg.factory.WebFactory — DECLARES_METHOD → gui.wgcg.factory.WebFactory.createWebRequester (Runtime class dictionary)
- gui.wgcg.factory.WebFactory — DECLARES_METHOD → gui.wgcg.factory.WebFactory.createWgcgRequester (Runtime class dictionary)
- gui.wgcg.factory.WebFactory — DECLARES_METHOD → gui.wgcg.factory.WebFactory.createWgcgRequestsController (Runtime class dictionary)
- gui.wgcg.factory.WebFactory — INHERITS → gui.wgcg.factory._WebFactory (Runtime class __bases__)
- gui.wgcg.factory.WebRequester — DECLARES_METHOD → gui.wgcg.factory.WebRequester.create_requester (Runtime class dictionary)
- gui.wgcg.factory.WebRequester — DECLARES_METHOD → gui.wgcg.factory.WebRequester.get_alive_status (Runtime class dictionary)
- gui.wgcg.factory.WebRequester — DECLARES_METHOD → gui.wgcg.factory.WebRequester.login (Runtime class dictionary)
- gui.wgcg.factory.WebRequester — DECLARES_METHOD → gui.wgcg.factory.WebRequester.logout (Runtime class dictionary)
- gui.wgcg.factory.WebRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.factory.WgcgRequester — DECLARES_METHOD → gui.wgcg.factory.WgcgRequester._doCall (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequester — DECLARES_METHOD → gui.wgcg.factory.WgcgRequester._getSenderMethod (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequester — DECLARES_METHOD → gui.wgcg.factory.WgcgRequester.doRequestEx (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequester — INHERITS → gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor (Runtime class __bases__)
- gui.wgcg.factory.WgcgRequestsController — DECLARES_METHOD → gui.wgcg.factory.WgcgRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequestsController — DECLARES_METHOD → gui.wgcg.factory.WgcgRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequestsController — DECLARES_METHOD → gui.wgcg.factory.WgcgRequestsController.fini (Runtime class dictionary)
- gui.wgcg.factory.WgcgRequestsController — INHERITS → gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.wgcg.factory._WebFactory — DECLARES_METHOD → gui.wgcg.factory._WebFactory.createTokenRequester (Runtime class dictionary)
- gui.wgcg.factory._WebFactory — DECLARES_METHOD → gui.wgcg.factory._WebFactory.createWebRequester (Runtime class dictionary)
- gui.wgcg.factory._WebFactory — DECLARES_METHOD → gui.wgcg.factory._WebFactory.createWgcgRequester (Runtime class dictionary)
- gui.wgcg.factory._WebFactory — DECLARES_METHOD → gui.wgcg.factory._WebFactory.createWgcgRequestsController (Runtime class dictionary)
- gui.wgcg.factory._WebFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.factory._Wgcg — DECLARES_METHOD → gui.wgcg.factory._Wgcg.defaults (Runtime class dictionary)
- gui.wgcg.factory._Wgcg — DECLARES_METHOD → gui.wgcg.factory._Wgcg.getAccessorType (Runtime class dictionary)
- gui.wgcg.factory._Wgcg — DECLARES_METHOD → gui.wgcg.factory._Wgcg.getGateUrl (Runtime class dictionary)
- gui.wgcg.factory._Wgcg — DECLARES_METHOD → gui.wgcg.factory._Wgcg.getLoginOnStart (Runtime class dictionary)
- gui.wgcg.factory._Wgcg — DECLARES_METHOD → gui.wgcg.factory._Wgcg.isEnabled (Runtime class dictionary)
- gui.wgcg.factory._Wgcg — DECLARES_METHOD → gui.wgcg.factory._Wgcg.isJwtEnabled (Runtime class dictionary)
- gui.wgcg.factory._Wgcg — INHERITS → helpers.server_settings._Wgcg (Runtime class __bases__)
- gui.wgcg.factory — EXPOSES_RUNTIME_INSTANCE → gui.wgcg.factory.WebFactory (Instance found in module global namespace)
- gui.wgcg.factory — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:02Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 49 relationships.
