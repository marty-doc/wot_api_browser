# gui.gift_system.wrappers runtime API

- Module: gui.gift_system.wrappers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:31Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.gift_system.wrappers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GiftsHistoryData", 
    "GiftsWebState", 
    "IncomeSysMessage", 
    "OpenedGiftData", 
    "SendGiftResponse", 
    "filterGiftHubsAction", 
    "hasGiftEventHub", 
    "ifMessagesAllowed", 
    "ifMessagesEnabled", 
    "namedtuple", 
    "skipNoHubsAction", 
    "wraps"
  ]
}

### gui.gift_system.wrappers.GiftsHistoryData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GiftsHistoryData(aggregated, detailed)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aggregated", 
    "detailed"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.gift_system.wrappers.GiftsHistoryData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData", 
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

### gui.gift_system.wrappers.GiftsHistoryData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GiftsHistoryData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData", 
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

### gui.gift_system.wrappers.GiftsHistoryData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GiftsHistoryData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData", 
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

### gui.gift_system.wrappers.GiftsHistoryData.aggregated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData"
}

### gui.gift_system.wrappers.GiftsHistoryData.detailed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData"
}

### gui.gift_system.wrappers.GiftsWebState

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

### gui.gift_system.wrappers.GiftsWebState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.GiftsWebState", 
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

### gui.gift_system.wrappers.GiftsWebState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GiftsWebState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.GiftsWebState", 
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

### gui.gift_system.wrappers.GiftsWebState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GiftsWebState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.GiftsWebState", 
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

### gui.gift_system.wrappers.GiftsWebState.executionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

### gui.gift_system.wrappers.GiftsWebState.expireDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

### gui.gift_system.wrappers.GiftsWebState.expireTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

### gui.gift_system.wrappers.GiftsWebState.sendLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

### gui.gift_system.wrappers.GiftsWebState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

### gui.gift_system.wrappers.IncomeSysMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

IncomeSysMessage(eventID, senderID, giftItemID, meta, executionTime)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "eventID", 
    "executionTime", 
    "giftItemID", 
    "meta", 
    "senderID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.gift_system.wrappers.IncomeSysMessage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage", 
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

### gui.gift_system.wrappers.IncomeSysMessage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new IncomeSysMessage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage", 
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

### gui.gift_system.wrappers.IncomeSysMessage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new IncomeSysMessage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage", 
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

### gui.gift_system.wrappers.IncomeSysMessage.eventID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

### gui.gift_system.wrappers.IncomeSysMessage.executionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

### gui.gift_system.wrappers.IncomeSysMessage.giftItemID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

### gui.gift_system.wrappers.IncomeSysMessage.meta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

### gui.gift_system.wrappers.IncomeSysMessage.senderID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

### gui.gift_system.wrappers.OpenedGiftData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OpenedGiftData(senderID, metaInfo)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "metaInfo", 
    "senderID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.gift_system.wrappers.OpenedGiftData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData", 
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

### gui.gift_system.wrappers.OpenedGiftData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OpenedGiftData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData", 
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

### gui.gift_system.wrappers.OpenedGiftData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OpenedGiftData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData", 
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

### gui.gift_system.wrappers.OpenedGiftData.metaInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData"
}

### gui.gift_system.wrappers.OpenedGiftData.senderID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData"
}

### gui.gift_system.wrappers.SendGiftResponse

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

### gui.gift_system.wrappers.SendGiftResponse._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse", 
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

### gui.gift_system.wrappers.SendGiftResponse._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SendGiftResponse object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse", 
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

### gui.gift_system.wrappers.SendGiftResponse._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SendGiftResponse object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse", 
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

### gui.gift_system.wrappers.SendGiftResponse.entitlementCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

### gui.gift_system.wrappers.SendGiftResponse.executionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

### gui.gift_system.wrappers.SendGiftResponse.meta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

### gui.gift_system.wrappers.SendGiftResponse.outCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

### gui.gift_system.wrappers.SendGiftResponse.receiverID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

### gui.gift_system.wrappers.SendGiftResponse.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

### gui.gift_system.wrappers.filterGiftHubsAction

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.wrappers.hasGiftEventHub

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.wrappers.ifMessagesAllowed

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "msgType", 
      "useQueue"
    ], 
    "code_flags": 3, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.wrappers.ifMessagesEnabled

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.wrappers.namedtuple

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

### gui.gift_system.wrappers.skipNoHubsAction

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.wrappers.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- gui.gift_system.wrappers.GiftsHistoryData — DECLARES_METHOD → gui.gift_system.wrappers.GiftsHistoryData._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsHistoryData — DECLARES_METHOD → gui.gift_system.wrappers.GiftsHistoryData._make (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsHistoryData — DECLARES_METHOD → gui.gift_system.wrappers.GiftsHistoryData._replace (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsHistoryData — DECLARES_PROPERTY → gui.gift_system.wrappers.GiftsHistoryData.aggregated (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsHistoryData — DECLARES_PROPERTY → gui.gift_system.wrappers.GiftsHistoryData.detailed (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsHistoryData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.GiftsWebState — DECLARES_METHOD → gui.gift_system.wrappers.GiftsWebState._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsWebState — DECLARES_METHOD → gui.gift_system.wrappers.GiftsWebState._make (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsWebState — DECLARES_METHOD → gui.gift_system.wrappers.GiftsWebState._replace (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsWebState — DECLARES_PROPERTY → gui.gift_system.wrappers.GiftsWebState.executionTime (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState — DECLARES_PROPERTY → gui.gift_system.wrappers.GiftsWebState.expireDelta (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState — DECLARES_PROPERTY → gui.gift_system.wrappers.GiftsWebState.expireTime (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState — DECLARES_PROPERTY → gui.gift_system.wrappers.GiftsWebState.sendLimit (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState — DECLARES_PROPERTY → gui.gift_system.wrappers.GiftsWebState.state (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.IncomeSysMessage — DECLARES_METHOD → gui.gift_system.wrappers.IncomeSysMessage._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.IncomeSysMessage — DECLARES_METHOD → gui.gift_system.wrappers.IncomeSysMessage._make (Runtime class dictionary)
- gui.gift_system.wrappers.IncomeSysMessage — DECLARES_METHOD → gui.gift_system.wrappers.IncomeSysMessage._replace (Runtime class dictionary)
- gui.gift_system.wrappers.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.wrappers.IncomeSysMessage.eventID (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.wrappers.IncomeSysMessage.executionTime (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.wrappers.IncomeSysMessage.giftItemID (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.wrappers.IncomeSysMessage.meta (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.wrappers.IncomeSysMessage.senderID (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.OpenedGiftData — DECLARES_METHOD → gui.gift_system.wrappers.OpenedGiftData._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.OpenedGiftData — DECLARES_METHOD → gui.gift_system.wrappers.OpenedGiftData._make (Runtime class dictionary)
- gui.gift_system.wrappers.OpenedGiftData — DECLARES_METHOD → gui.gift_system.wrappers.OpenedGiftData._replace (Runtime class dictionary)
- gui.gift_system.wrappers.OpenedGiftData — DECLARES_PROPERTY → gui.gift_system.wrappers.OpenedGiftData.metaInfo (Runtime property descriptor)
- gui.gift_system.wrappers.OpenedGiftData — DECLARES_PROPERTY → gui.gift_system.wrappers.OpenedGiftData.senderID (Runtime property descriptor)
- gui.gift_system.wrappers.OpenedGiftData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_METHOD → gui.gift_system.wrappers.SendGiftResponse._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_METHOD → gui.gift_system.wrappers.SendGiftResponse._make (Runtime class dictionary)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_METHOD → gui.gift_system.wrappers.SendGiftResponse._replace (Runtime class dictionary)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_PROPERTY → gui.gift_system.wrappers.SendGiftResponse.entitlementCode (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_PROPERTY → gui.gift_system.wrappers.SendGiftResponse.executionTime (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_PROPERTY → gui.gift_system.wrappers.SendGiftResponse.meta (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_PROPERTY → gui.gift_system.wrappers.SendGiftResponse.outCount (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_PROPERTY → gui.gift_system.wrappers.SendGiftResponse.receiverID (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse — DECLARES_PROPERTY → gui.gift_system.wrappers.SendGiftResponse.state (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:31Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 40 relationships.
