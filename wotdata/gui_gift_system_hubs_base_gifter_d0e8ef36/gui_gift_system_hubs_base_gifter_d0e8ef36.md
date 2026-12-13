# gui.gift_system.hubs.base.gifter runtime API

- Module: gui.gift_system.hubs.base.gifter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:46:40Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.base.gifter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseHubSubsystem", 
    "GiftEventBaseGifter", 
    "GiftSystemSendGiftCtx", 
    "GifterResponseState", 
    "IGiftEventGifter", 
    "IWebController", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "isLongDisconnectedFromCenter", 
    "typing"
  ]
}

### gui.gift_system.hubs.base.gifter.BaseHubSubsystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_settings", 
    "destroy", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.base.gifter.BaseHubSubsystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.BaseHubSubsystem"
}

### gui.gift_system.hubs.base.gifter.BaseHubSubsystem.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.BaseHubSubsystem"
}

### gui.gift_system.hubs.base.gifter.BaseHubSubsystem.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.BaseHubSubsystem"
}

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_GiftEventBaseGifter__doExternalRequest", 
    "_GiftEventBaseGifter__requestCtx", 
    "_GiftEventBaseGifter__responseCallback", 
    "_GiftEventBaseGifter__webController", 
    "_isRequestsEnabled", 
    "destroy", 
    "getActiveRequest", 
    "getRequestRestriction", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
  ]
}

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter._isRequestsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.getActiveRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.getRequestRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.sendGift

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getEntitlementCode", 
    "getMetaInfo", 
    "getReceiverID", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getDataObj

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getDefDataObj

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getEntitlementCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getMetaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getReceiverID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

### gui.gift_system.hubs.base.gifter.GifterResponseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_DISCONNECTED", 
    "REQUESTS_DISABLED", 
    "REQUEST_IN_PROGRESS", 
    "WEB_FAILURE", 
    "WEB_SUCCESS", 
    "WGCG_NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.gift_system.hubs.base.gifter.IGiftEventGifter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getActiveRequest", 
    "getRequestRestriction", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
  ]
}

### gui.gift_system.hubs.base.gifter.IGiftEventGifter.getActiveRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
}

### gui.gift_system.hubs.base.gifter.IGiftEventGifter.getRequestRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
}

### gui.gift_system.hubs.base.gifter.IGiftEventGifter.sendGift

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
}

### gui.gift_system.hubs.base.gifter.IWebController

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

### gui.gift_system.hubs.base.gifter.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

### gui.gift_system.hubs.base.gifter.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.gift_system.hubs.base.gifter.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.gift_system.hubs.base.gifter.isLongDisconnectedFromCenter

- Kind: function
- Signature: ()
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

- gui.gift_system.hubs.base.gifter.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.BaseHubSubsystem.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.BaseHubSubsystem.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.BaseHubSubsystem — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.BaseHubSubsystem.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.BaseHubSubsystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftEventBaseGifter._isRequestsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.getActiveRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.getRequestRestriction (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter — INHERITS → gui.gift_system.hubs.base.gifter.IGiftEventGifter (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getDataObj (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getDefDataObj (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getEntitlementCode (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getMetaInfo (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getReceiverID (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getRequestType (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isCaching (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isClanSyncRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.GifterResponseState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.IGiftEventGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IGiftEventGifter.getActiveRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IGiftEventGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IGiftEventGifter.getRequestRestriction (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IGiftEventGifter — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IGiftEventGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IGiftEventGifter — INHERITS → gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.addListener (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.changeState (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.fini (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.getAccountProfile (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.getClanCommonData (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.getClanDbID (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.getClanDossier (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.getLimits (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.getStateID (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.getWebRequester (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.init (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.invalidate (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.isAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.isEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.isLoggedOn (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.login (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.onStateUpdated (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.removeListener (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.requestUsers (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.resyncLogin (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.sendRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.start (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.stop (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_METHOD → gui.gift_system.hubs.base.gifter.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController — DECLARES_PROPERTY → gui.gift_system.hubs.base.gifter.IWebController.isStarted (Runtime property descriptor)
- gui.gift_system.hubs.base.gifter.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.gift_system.hubs.base.gifter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:40Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 56 relationships.
