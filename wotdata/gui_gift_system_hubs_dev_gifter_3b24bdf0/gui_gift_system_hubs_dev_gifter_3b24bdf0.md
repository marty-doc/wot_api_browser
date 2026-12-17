# gui.gift_system.hubs.dev.gifter runtime API

- Module: gui.gift_system.hubs.dev.gifter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:27Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.dev.gifter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GiftEventBaseGifter", 
    "GiftEventDevGifter", 
    "GifterResponseState", 
    "IDevMessagesPusher", 
    "_logger", 
    "adisp_process", 
    "logging", 
    "text_styles"
  ]
}

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter._isRequestsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/gifter.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/gifter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.getActiveRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/gifter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.getRequestRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/gifter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.sendGift

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.gifter.GiftEventDevGifter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_formatMessage", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

### gui.gift_system.hubs.dev.gifter.GiftEventDevGifter._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventDevGifter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/gifter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.gifter.GiftEventDevGifter.sendGift

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.GiftEventDevGifter", 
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

### gui.gift_system.hubs.dev.gifter.GifterResponseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.gift_system.hubs.dev.gifter.IDevMessagesPusher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_formatMessage", 
    "_pushClientMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.dev.gifter.IDevMessagesPusher._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.IDevMessagesPusher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.gifter.IDevMessagesPusher._pushClientMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.gifter.IDevMessagesPusher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/__init__.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.gifter._logger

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

### gui.gift_system.hubs.dev.gifter.adisp_process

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

- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter._isRequestsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.getActiveRequest (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.getRequestRestriction (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventBaseGifter — INHERITS → gui.gift_system.hubs.base.gifter.IGiftEventGifter (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.GiftEventDevGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.GiftEventDevGifter._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventDevGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.GiftEventDevGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.GiftEventDevGifter — INHERITS → gui.gift_system.hubs.base.gifter.GiftEventBaseGifter (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.GiftEventDevGifter — INHERITS → gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.GifterResponseState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.gifter.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.gifter.IDevMessagesPusher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev.gifter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.gifter — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.gift_system.hubs.dev.gifter — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:27Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.
