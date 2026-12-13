# gui.battle_control.requests.controller runtime API

- Module: gui.battle_control.requests.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:28Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### gui.battle_control.requests.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AVATAR_REQUEST_TYPE", 
    "AccountCommands", 
    "AvatarRequestsController", 
    "BigWorld", 
    "DEFAULT_COOLDOWN", 
    "Int32IDGenerator", 
    "LOG_WARNING", 
    "MessengerEntry", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager", 
    "RequestsByIDProcessor", 
    "RequestsController", 
    "_AvatarCooldownManager", 
    "_AvatarRequester", 
    "absolute_import", 
    "g_settings", 
    "i18n", 
    "namedtuple"
  ]
}

### gui.battle_control.requests.controller.AVATAR_REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SEND_INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.requests.controller.AvatarRequestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "sendInvites"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

### gui.battle_control.requests.controller.AvatarRequestsController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.AvatarRequestsController"
}

### gui.battle_control.requests.controller.AvatarRequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.AvatarRequestsController"
}

### gui.battle_control.requests.controller.AvatarRequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.AvatarRequestsController"
}

### gui.battle_control.requests.controller.AvatarRequestsController.sendInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.AvatarRequestsController"
}

### gui.battle_control.requests.controller.DEFAULT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.requests.controller.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.requests.controller.Int32IDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.requests.controller.Int32IDGenerator"
}

### gui.battle_control.requests.controller.Int32IDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.Int32IDGenerator"
}

### gui.battle_control.requests.controller.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.requests.controller.REQUEST_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.requests.controller.RequestCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.requests.controller.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.getCommonCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.getCoolDownMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.getTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.isInProcess

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.reset

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestCooldownManager.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestCooldownManager"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_doCall", 
    "_getSenderMethod", 
    "_makeResponse", 
    "_onResponseReceived", 
    "_sendNextRequest", 
    "_sendRequest", 
    "_startProcessing", 
    "_stopProcessing", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "doRequestChainEx", 
    "doRequestEx", 
    "fini", 
    "getSender", 
    "init", 
    "stopProcessing", 
    "stopWithFailure"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.requests.controller.RequestsByIDProcessor._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor._getSenderMethod

- Kind: method
- Signature: (self, sender, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor._makeResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor._onResponseReceived

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor._sendNextRequest

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor._sendRequest

- Kind: method
- Signature: (self, ctx, methodName, chain, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor._startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor._stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRawRequest

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestChainEx

- Kind: method
- Signature: (self, ctx, callback, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestEx

- Kind: method
- Signature: (self, ctx, callback, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.getSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsByIDProcessor.stopWithFailure

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsByIDProcessor"
}

### gui.battle_control.requests.controller.RequestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_RequestsController__callbackWrapper", 
    "_RequestsController__clearDelayedRequest", 
    "_RequestsController__clearWaiters", 
    "_RequestsController__doNextRequest", 
    "_RequestsController__doRequestError", 
    "_RequestsController__loadDelayedRequest", 
    "_RequestsController__onTimeout", 
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "getCooldownTime", 
    "hasHandler", 
    "isInCooldown", 
    "isProcessing", 
    "request", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.requests.controller.RequestsController._RequestsController__callbackWrapper

- Kind: method
- Signature: (self, ctx, callback, cooldown, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController._RequestsController__clearDelayedRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController._RequestsController__clearWaiters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController._RequestsController__doNextRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController._RequestsController__doRequestError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController._RequestsController__loadDelayedRequest

- Kind: method
- Signature: (self, seconds, ctx, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController._RequestsController__onTimeout

- Kind: method
- Signature: (self, cb, requestType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController.getCooldownTime

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController.hasHandler

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController.isInCooldown

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController.isProcessing

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller.RequestsController.stopProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller.RequestsController"
}

### gui.battle_control.requests.controller._AvatarCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_showSysMessage", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.battle_control.requests.controller._AvatarCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller._AvatarCooldownManager"
}

### gui.battle_control.requests.controller._AvatarCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller._AvatarCooldownManager"
}

### gui.battle_control.requests.controller._AvatarCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller._AvatarCooldownManager"
}

### gui.battle_control.requests.controller._AvatarRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Response", 
    "_doCall", 
    "_makeResponse", 
    "getSender"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

### gui.battle_control.requests.controller._AvatarRequester._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller._AvatarRequester"
}

### gui.battle_control.requests.controller._AvatarRequester._makeResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller._AvatarRequester"
}

### gui.battle_control.requests.controller._AvatarRequester.getSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.requests.controller._AvatarRequester"
}

### gui.battle_control.requests.controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.battle_control.requests.controller.AVATAR_REQUEST_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.requests.controller.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.AvatarRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.battle_control.requests.controller.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.AvatarRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.battle_control.requests.controller.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.AvatarRequestsController.fini (Runtime class dictionary)
- gui.battle_control.requests.controller.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.AvatarRequestsController.sendInvites (Runtime class dictionary)
- gui.battle_control.requests.controller.AvatarRequestsController — INHERITS → gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.battle_control.requests.controller.Int32IDGenerator — DECLARES_METHOD → gui.battle_control.requests.controller.Int32IDGenerator.next (Runtime class dictionary)
- gui.battle_control.requests.controller.Int32IDGenerator — DECLARES_PROPERTY → gui.battle_control.requests.controller.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.battle_control.requests.controller.Int32IDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller.REQUEST_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.process (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.reset (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller.RequestCooldownManager.validate (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor._getSenderMethod (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor._onResponseReceived (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor._sendNextRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor._sendRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor._startProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor._stopProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.doRawRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.doRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestChain (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestChainEx (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.doRequestEx (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.fini (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.init (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.stopProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsByIDProcessor.stopWithFailure (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsByIDProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._RequestsController__callbackWrapper (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._RequestsController__clearDelayedRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._RequestsController__clearWaiters (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._RequestsController__doNextRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._RequestsController__doRequestError (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._RequestsController__loadDelayedRequest (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._RequestsController__onTimeout (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController.fini (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController.getCooldownTime (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController.hasHandler (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController.isInCooldown (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController.isProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController.request (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — DECLARES_METHOD → gui.battle_control.requests.controller.RequestsController.stopProcessing (Runtime class dictionary)
- gui.battle_control.requests.controller.RequestsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.controller._AvatarCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller._AvatarCooldownManager._showSysMessage (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller._AvatarCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarCooldownManager — DECLARES_METHOD → gui.battle_control.requests.controller._AvatarCooldownManager.lookupName (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.battle_control.requests.controller._AvatarRequester — DECLARES_METHOD → gui.battle_control.requests.controller._AvatarRequester._doCall (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarRequester — DECLARES_METHOD → gui.battle_control.requests.controller._AvatarRequester._makeResponse (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarRequester — DECLARES_METHOD → gui.battle_control.requests.controller._AvatarRequester.getSender (Runtime class dictionary)
- gui.battle_control.requests.controller._AvatarRequester — INHERITS → gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.battle_control.requests.controller — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.battle_control.requests.controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.requests.controller — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.battle_control.requests.controller — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:18Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 72 relationships.
