# gui.entitlements.entitlements_requester runtime API

- Module: gui.entitlements.entitlements_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:05Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.entitlements.entitlements_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AgateGetInventoryEntitlementsCtx", 
    "CallbackDelayer", 
    "EntitlementsRequester", 
    "IWebController", 
    "_EntitlementsRequest", 
    "_logger", 
    "adisp_process", 
    "copy", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_AgateGetInventoryEntitlementsCtx__entitlementsFilter", 
    "_AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues", 
    "_FilterKeys", 
    "_FilterOperators", 
    "createFilterByCodes", 
    "createFilterByTags", 
    "getEntitlementsFilter", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues

- Kind: method
- Signature: (cls, valuesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "valuesList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/contexts.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.createFilterByCodes

- Kind: method
- Signature: (cls, codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "codes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/contexts.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.createFilterByTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/contexts.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/contexts.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/contexts.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/contexts.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/contexts.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/contexts.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.entitlements.entitlements_requester.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.entitlements.entitlements_requester.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.entitlements.entitlements_requester.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.EntitlementsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EntitlementsRequester__findRequest", 
    "_EntitlementsRequester__onRequestDone", 
    "clear", 
    "requestByCodes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.entitlements.entitlements_requester.EntitlementsRequester._EntitlementsRequester__findRequest

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.EntitlementsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.EntitlementsRequester._EntitlementsRequester__onRequestDone

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.EntitlementsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.EntitlementsRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.EntitlementsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.EntitlementsRequester.requestByCodes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.EntitlementsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "codes", 
      "retryTimes", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester.IWebController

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

### gui.entitlements.entitlements_requester.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.entitlements_requester.IWebController"
}

### gui.entitlements.entitlements_requester.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester.IWebController", 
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

### gui.entitlements.entitlements_requester._EntitlementsRequest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EntitlementsRequest__DEFAULT_RETRY_TIMES", 
    "_EntitlementsRequest__clear", 
    "_EntitlementsRequest__formatResult", 
    "_EntitlementsRequest__getDelayer", 
    "_EntitlementsRequest__getNextRetryTime", 
    "_EntitlementsRequest__sendResult", 
    "_EntitlementsRequest__skipRetry", 
    "_EntitlementsRequest__web", 
    "addCallback", 
    "clear", 
    "hasSameContext", 
    "send"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__formatResult

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__getDelayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__getNextRetryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__sendResult

- Kind: method
- Signature: (self, isSuccess, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSuccess", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__skipRetry

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest.addCallback

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest.hasSameContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/entitlements/entitlements_requester.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.entitlements.entitlements_requester._EntitlementsRequest.send

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.entitlements.entitlements_requester._EntitlementsRequest", 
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

### gui.entitlements.entitlements_requester._logger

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

### gui.entitlements.entitlements_requester.adisp_process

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.createFilterByCodes (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.createFilterByTags (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.getRequestType (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isCaching (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — DECLARES_METHOD → gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.entitlements.entitlements_requester.AgateGetInventoryEntitlementsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.entitlements.entitlements_requester.CallbackDelayer — DECLARES_METHOD → gui.entitlements.entitlements_requester.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer — DECLARES_METHOD → gui.entitlements.entitlements_requester.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer — DECLARES_METHOD → gui.entitlements.entitlements_requester.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer — DECLARES_METHOD → gui.entitlements.entitlements_requester.CallbackDelayer.destroy (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer — DECLARES_METHOD → gui.entitlements.entitlements_requester.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer — DECLARES_METHOD → gui.entitlements.entitlements_requester.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.entitlements.entitlements_requester.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.entitlements.entitlements_requester.EntitlementsRequester — DECLARES_METHOD → gui.entitlements.entitlements_requester.EntitlementsRequester._EntitlementsRequester__findRequest (Runtime class dictionary)
- gui.entitlements.entitlements_requester.EntitlementsRequester — DECLARES_METHOD → gui.entitlements.entitlements_requester.EntitlementsRequester._EntitlementsRequester__onRequestDone (Runtime class dictionary)
- gui.entitlements.entitlements_requester.EntitlementsRequester — DECLARES_METHOD → gui.entitlements.entitlements_requester.EntitlementsRequester.clear (Runtime class dictionary)
- gui.entitlements.entitlements_requester.EntitlementsRequester — DECLARES_METHOD → gui.entitlements.entitlements_requester.EntitlementsRequester.requestByCodes (Runtime class dictionary)
- gui.entitlements.entitlements_requester.EntitlementsRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.addListener (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.changeState (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.fini (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.getAccountProfile (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.getClanCommonData (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.getClanDbID (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.getClanDossier (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.getLimits (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.getStateID (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.getWebRequester (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.init (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.invalidate (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.isAvailable (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.isEnabled (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.isLoggedOn (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.login (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.onStateUpdated (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.removeListener (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.requestUsers (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.resyncLogin (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.sendRequest (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.start (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.stop (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_METHOD → gui.entitlements.entitlements_requester.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.entitlements_requester.IWebController — DECLARES_PROPERTY → gui.entitlements.entitlements_requester.IWebController.isStarted (Runtime property descriptor)
- gui.entitlements.entitlements_requester.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__clear (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__formatResult (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__getDelayer (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__getNextRetryTime (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__sendResult (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest._EntitlementsRequest__skipRetry (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest.addCallback (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest.clear (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest.hasSameContext (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — DECLARES_METHOD → gui.entitlements.entitlements_requester._EntitlementsRequest.send (Runtime class dictionary)
- gui.entitlements.entitlements_requester._EntitlementsRequest — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.entitlements.entitlements_requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.entitlements.entitlements_requester — IMPORTS → copy (Runtime module namespace reference)
- gui.entitlements.entitlements_requester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.entitlements.entitlements_requester — IMPORTS → logging (Runtime module namespace reference)
- gui.entitlements.entitlements_requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:05Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 65 relationships.
