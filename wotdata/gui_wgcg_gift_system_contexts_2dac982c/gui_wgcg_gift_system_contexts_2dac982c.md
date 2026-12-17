# gui.wgcg.gift_system.contexts runtime API

- Module: gui.wgcg.gift_system.contexts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:04Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.wgcg.gift_system.contexts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CommonWebRequestCtx", 
    "GiftSystemSendGiftCtx", 
    "GiftSystemStateCtx", 
    "GiftsWebState", 
    "SendGiftResponse", 
    "WebRequestDataType", 
    "_logger", 
    "_packEventWebState", 
    "logging", 
    "makeTupleByDict", 
    "time", 
    "typing"
  ]
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx._getOwnClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getDataObj

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getDefDataObj

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getEntitlementCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getMetaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getReceiverID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getReqEventIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftSystemStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.GiftsWebState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GiftsWebState(sendLimit, expireTime, expireDelta, executionTime, state)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "executionTime", 
    "expireDelta", 
    "expireTime", 
    "sendLimit", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.wgcg.gift_system.contexts.GiftsWebState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState", 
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

### gui.wgcg.gift_system.contexts.GiftsWebState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GiftsWebState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState", 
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

### gui.wgcg.gift_system.contexts.GiftsWebState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GiftsWebState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState", 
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

### gui.wgcg.gift_system.contexts.GiftsWebState.executionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

### gui.wgcg.gift_system.contexts.GiftsWebState.expireDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

### gui.wgcg.gift_system.contexts.GiftsWebState.expireTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

### gui.wgcg.gift_system.contexts.GiftsWebState.sendLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

### gui.wgcg.gift_system.contexts.GiftsWebState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.GiftsWebState"
}

### gui.wgcg.gift_system.contexts.SendGiftResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SendGiftResponse(state, receiverID, outCount, entitlementCode, meta, executionTime)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entitlementCode", 
    "executionTime", 
    "meta", 
    "outCount", 
    "receiverID", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.wgcg.gift_system.contexts.SendGiftResponse._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse", 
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

### gui.wgcg.gift_system.contexts.SendGiftResponse._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SendGiftResponse object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse", 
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

### gui.wgcg.gift_system.contexts.SendGiftResponse._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SendGiftResponse object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse", 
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

### gui.wgcg.gift_system.contexts.SendGiftResponse.entitlementCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

### gui.wgcg.gift_system.contexts.SendGiftResponse.executionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

### gui.wgcg.gift_system.contexts.SendGiftResponse.meta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

### gui.wgcg.gift_system.contexts.SendGiftResponse.outCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

### gui.wgcg.gift_system.contexts.SendGiftResponse.receiverID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

### gui.wgcg.gift_system.contexts.SendGiftResponse.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.gift_system.contexts.SendGiftResponse"
}

### gui.wgcg.gift_system.contexts.WebRequestDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.gift_system.contexts._logger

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

### gui.wgcg.gift_system.contexts._packEventWebState

- Kind: function
- Signature: (eventData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/contexts.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.gift_system.contexts.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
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

- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.CommonWebRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getEntitlementCode (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getMetaInfo (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getReceiverID (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isCaching (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemSendGiftCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getReqEventIds (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemStateCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isCaching (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftSystemStateCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftSystemStateCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.GiftsWebState — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftsWebState._asdict (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftsWebState — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftsWebState._make (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftsWebState — DECLARES_METHOD → gui.wgcg.gift_system.contexts.GiftsWebState._replace (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.GiftsWebState — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.GiftsWebState.executionTime (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.GiftsWebState.expireDelta (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.GiftsWebState.expireTime (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.GiftsWebState.sendLimit (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.GiftsWebState.state (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.GiftsWebState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_METHOD → gui.wgcg.gift_system.contexts.SendGiftResponse._asdict (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_METHOD → gui.wgcg.gift_system.contexts.SendGiftResponse._make (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_METHOD → gui.wgcg.gift_system.contexts.SendGiftResponse._replace (Runtime class dictionary)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.SendGiftResponse.entitlementCode (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.SendGiftResponse.executionTime (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.SendGiftResponse.meta (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.SendGiftResponse.outCount (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.SendGiftResponse.receiverID (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse — DECLARES_PROPERTY → gui.wgcg.gift_system.contexts.SendGiftResponse.state (Runtime property descriptor)
- gui.wgcg.gift_system.contexts.SendGiftResponse — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.wgcg.gift_system.contexts.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.gift_system.contexts — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgcg.gift_system.contexts — IMPORTS → logging (Runtime module namespace reference)
- gui.wgcg.gift_system.contexts — IMPORTS → time (Runtime module namespace reference)
- gui.wgcg.gift_system.contexts — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:04Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 51 relationships.
