# gui.shared.utils.requesters.abstract runtime API

- Module: gui.shared.utils.requesters.abstract
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:43Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.abstract

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AbstractRequester", 
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "ClientRequestsByIDProcessor", 
    "DataRequestCtx", 
    "DataRequestsByIDProcessor", 
    "Int32IDGenerator", 
    "RES_FAILURE", 
    "RES_SUCCESS", 
    "ReprInjector", 
    "RequestCtx", 
    "RequestsByIDProcessor", 
    "Response", 
    "Waiting", 
    "_Response", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "code2str", 
    "isCodeValid", 
    "isPlayerAccount", 
    "logging", 
    "namedtuple", 
    "wg_async"
  ]
}

### gui.shared.utils.requesters.abstract.AbstractRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "_requestCache", 
    "_response", 
    "clear", 
    "isSynced", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.abstract.AbstractRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

### gui.shared.utils.requesters.abstract.AbstractRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

### gui.shared.utils.requesters.abstract.AbstractRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

### gui.shared.utils.requesters.abstract.AbstractRequester._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

### gui.shared.utils.requesters.abstract.AbstractRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

### gui.shared.utils.requesters.abstract.AbstractRequester.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

### gui.shared.utils.requesters.abstract.AbstractRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester"
}

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_doCall", 
    "_makeResponse", 
    "fini", 
    "getSender"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._makeResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.getSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.DataRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "stopProcessing"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.shared.utils.requesters.abstract.DataRequestCtx.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestCtx"
}

### gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doCall", 
    "_onResponseReceived"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

### gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._onResponseReceived

- Kind: method
- Signature: (self, requestID, result, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.Int32IDGenerator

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

### gui.shared.utils.requesters.abstract.Int32IDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract.Int32IDGenerator"
}

### gui.shared.utils.requesters.abstract.Int32IDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Int32IDGenerator"
}

### gui.shared.utils.requesters.abstract.RES_FAILURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.abstract.RES_SUCCESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.abstract.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.abstract.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ReprInjector"
}

### gui.shared.utils.requesters.abstract.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ReprInjector"
}

### gui.shared.utils.requesters.abstract.RequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_callback", 
    "_waitingID", 
    "clear", 
    "getCooldown", 
    "getRequestType", 
    "getSingulizerKey", 
    "getWaitingID", 
    "isProcessing", 
    "onResponseReceived", 
    "setWaitingID", 
    "startProcessing", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.abstract.RequestCtx.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.getWaitingID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.isProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.onResponseReceived

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.setWaitingID

- Kind: method
- Signature: (self, waitingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestCtx.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor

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

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._getSenderMethod

- Kind: method
- Signature: (self, sender, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._makeResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._onResponseReceived

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendNextRequest

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendRequest

- Kind: method
- Signature: (self, ctx, methodName, chain, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRawRequest

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChainEx

- Kind: method
- Signature: (self, ctx, callback, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestEx

- Kind: method
- Signature: (self, ctx, callback, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.getSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopWithFailure

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
}

### gui.shared.utils.requesters.abstract.Response

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

### gui.shared.utils.requesters.abstract.Response.getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

### gui.shared.utils.requesters.abstract.Response.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

### gui.shared.utils.requesters.abstract.Response.getExtraCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

### gui.shared.utils.requesters.abstract.Response.getHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

### gui.shared.utils.requesters.abstract.Response.getTxtString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

### gui.shared.utils.requesters.abstract.Response.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response"
}

### gui.shared.utils.requesters.abstract.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### gui.shared.utils.requesters.abstract.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting"
}

### gui.shared.utils.requesters.abstract._Response

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Response(code, txtStr, data, extraCode, headers)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "code", 
    "data", 
    "extraCode", 
    "headers", 
    "txtStr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.abstract._Response._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

### gui.shared.utils.requesters.abstract._Response._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Response object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

### gui.shared.utils.requesters.abstract._Response._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Response object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

### gui.shared.utils.requesters.abstract._Response.code

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

### gui.shared.utils.requesters.abstract._Response.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

### gui.shared.utils.requesters.abstract._Response.extraCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

### gui.shared.utils.requesters.abstract._Response.headers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

### gui.shared.utils.requesters.abstract._Response.txtStr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.abstract._Response"
}

### gui.shared.utils.requesters.abstract._logger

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

### gui.shared.utils.requesters.abstract.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.abstract.code2str

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.abstract.isCodeValid

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.abstract.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.abstract.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.abstract.wg_async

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

- gui.shared.utils.requesters.abstract.AbstractRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractRequester._response (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractRequester.isSynced (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractRequester.request (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.fini (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor — INHERITS → gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.DataRequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.DataRequestCtx.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.DataRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor — INHERITS → gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.Int32IDGenerator — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Int32IDGenerator.next (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Int32IDGenerator — DECLARES_PROPERTY → gui.shared.utils.requesters.abstract.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.shared.utils.requesters.abstract.Int32IDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.ReprInjector — DECLARES_METHOD → gui.shared.utils.requesters.abstract.ReprInjector.simple (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ReprInjector — DECLARES_METHOD → gui.shared.utils.requesters.abstract.ReprInjector.withParent (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.clear (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.getCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.getRequestType (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.getSingulizerKey (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.getWaitingID (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.isProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.setWaitingID (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.startProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestCtx.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor._getSenderMethod (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor._onResponseReceived (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendNextRequest (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendRequest (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor._startProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor._stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRawRequest (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequest (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChain (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChainEx (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestEx (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.fini (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.init (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopProcessing (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — DECLARES_METHOD → gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopWithFailure (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.RequestsByIDProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Response.getCode (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Response.getData (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Response.getExtraCode (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Response.getHeaders (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Response.getTxtString (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Response.isSuccess (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Response — INHERITS → gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.close (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.hide (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.isOpened (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.isVisible (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.resume (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.rollback (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.show (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.snapshort (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — DECLARES_METHOD → gui.shared.utils.requesters.abstract.Waiting.suspend (Runtime class dictionary)
- gui.shared.utils.requesters.abstract.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.abstract._Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract._Response._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.abstract._Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract._Response._make (Runtime class dictionary)
- gui.shared.utils.requesters.abstract._Response — DECLARES_METHOD → gui.shared.utils.requesters.abstract._Response._replace (Runtime class dictionary)
- gui.shared.utils.requesters.abstract._Response — DECLARES_PROPERTY → gui.shared.utils.requesters.abstract._Response.code (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response — DECLARES_PROPERTY → gui.shared.utils.requesters.abstract._Response.data (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response — DECLARES_PROPERTY → gui.shared.utils.requesters.abstract._Response.extraCode (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response — DECLARES_PROPERTY → gui.shared.utils.requesters.abstract._Response.headers (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response — DECLARES_PROPERTY → gui.shared.utils.requesters.abstract._Response.txtStr (Runtime property descriptor)
- gui.shared.utils.requesters.abstract._Response — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.abstract — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.abstract — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.abstract — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:43Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 95 relationships.
