# gui.shared.utils.requesters.RequestsController runtime API

- Module: gui.shared.utils.requesters.RequestsController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:47Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.RequestsController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager", 
    "RequestSingulizer", 
    "RequestsController", 
    "_NoCooldownsManager", 
    "absolute_import", 
    "partial", 
    "safeCancelCallback"
  ]
}

### gui.shared.utils.requesters.RequestsController.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.RequestsController.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.RequestsController.REQUEST_SCOPE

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

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager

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

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getCommonCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getCoolDownMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.isInProcess

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.reset

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestCooldownManager.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestCooldownManager"
}

### gui.shared.utils.requesters.RequestsController.RequestSingulizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "processResult", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.RequestsController.RequestSingulizer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestSingulizer"
}

### gui.shared.utils.requesters.RequestsController.RequestSingulizer.processResult

- Kind: method
- Signature: (self, ctx, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestSingulizer"
}

### gui.shared.utils.requesters.RequestsController.RequestSingulizer.register

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestSingulizer"
}

### gui.shared.utils.requesters.RequestsController.RequestsController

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

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__callbackWrapper

- Kind: method
- Signature: (self, ctx, callback, cooldown, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__clearDelayedRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__clearWaiters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__doNextRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__doRequestError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__loadDelayedRequest

- Kind: method
- Signature: (self, seconds, ctx, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__onTimeout

- Kind: method
- Signature: (self, cb, requestType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController.getCooldownTime

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController.hasHandler

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController.isInCooldown

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController.isProcessing

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController.RequestsController.stopProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController.RequestsController"
}

### gui.shared.utils.requesters.RequestsController._NoCooldownsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.shared.utils.requesters.RequestsController._NoCooldownsManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController._NoCooldownsManager"
}

### gui.shared.utils.requesters.RequestsController._NoCooldownsManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.RequestsController._NoCooldownsManager"
}

### gui.shared.utils.requesters.RequestsController.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.RequestsController.safeCancelCallback

- Kind: function
- Signature: (callbackID)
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

- gui.shared.utils.requesters.RequestsController.REQUEST_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.process (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.reset (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestCooldownManager.validate (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController.RequestSingulizer — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestSingulizer.clear (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestSingulizer — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestSingulizer.processResult (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestSingulizer — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestSingulizer.register (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestSingulizer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__callbackWrapper (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__clearDelayedRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__clearWaiters (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__doNextRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__doRequestError (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__loadDelayedRequest (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._RequestsController__onTimeout (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController.fini (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController.getCooldownTime (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController.hasHandler (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController.isInCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController.isProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController.request (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController.RequestsController.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController.RequestsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController._NoCooldownsManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController._NoCooldownsManager.getDefaultCoolDown (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController._NoCooldownsManager — DECLARES_METHOD → gui.shared.utils.requesters.RequestsController._NoCooldownsManager.lookupName (Runtime class dictionary)
- gui.shared.utils.requesters.RequestsController._NoCooldownsManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.RequestsController — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:47Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 41 relationships.
