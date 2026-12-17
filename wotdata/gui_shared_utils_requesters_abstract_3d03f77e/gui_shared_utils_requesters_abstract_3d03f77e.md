# gui.shared.utils.requesters.abstract runtime API

- Module: gui.shared.utils.requesters.abstract
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:23Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.abstract

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractRequester._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resID", 
      "value", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractRequester.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractRequester", 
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

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor._makeResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "txtMsg", 
      "data", 
      "ctx", 
      "extraCode", 
      "headers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "", 
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor.getSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.DataRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor._onResponseReceived

- Kind: method
- Signature: (self, requestID, result, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.DataRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "result", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.Int32IDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 2, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.getWaitingID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.isProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.onResponseReceived

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.setWaitingID

- Kind: method
- Signature: (self, waitingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestCtx.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._getSenderMethod

- Kind: method
- Signature: (self, sender, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sender", 
      "methodName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._makeResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "txtMsg", 
      "data", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._onResponseReceived

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "result"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendNextRequest

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._sendRequest

- Kind: method
- Signature: (self, ctx, methodName, chain, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "methodName", 
      "chain"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor._stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "reason", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRawRequest

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "methodName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestChainEx

- Kind: method
- Signature: (self, ctx, callback, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "chain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.doRequestEx

- Kind: method
- Signature: (self, ctx, callback, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "methodName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.getSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resCode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.RequestsByIDProcessor.stopWithFailure

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.RequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "reason", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.Response

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.shared.utils.requesters.abstract.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.Response.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.Response.getExtraCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.Response.getHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.Response.getTxtString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.Response.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.Waiting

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

### gui.shared.utils.requesters.abstract.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract.Waiting", 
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

### gui.shared.utils.requesters.abstract._Response

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Response(code, txtStr, data, extraCode, headers)

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.shared.utils.requesters.abstract._Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract._Response._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Response object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract._Response", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract._Response._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Response object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.abstract._Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.code2str

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.isCodeValid

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountCommands.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.abstract.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.abstract.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- 2026-12-17T12:47:23Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 95 relationships.
