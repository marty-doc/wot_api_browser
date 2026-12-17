# gui.gift_system.requesters.base_requester runtime API

- Module: gui.gift_system.requesters.base_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:29Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.gift_system.requesters.base_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "GiftSystemBaseRequester", 
    "IGiftSystemRequester", 
    "adisp_async", 
    "adisp_process", 
    "typing"
  ]
}

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GiftSystemBaseRequester__callbackID", 
    "_GiftSystemBaseRequester__invoke", 
    "_GiftSystemBaseRequester__isProcessing", 
    "_GiftSystemBaseRequester__readyCallback", 
    "_GiftSystemBaseRequester__reqEventIds", 
    "_doExternalRequest", 
    "_getInvokeDelay", 
    "destroy", 
    "isProcessing", 
    "request", 
    "stop"
  ], 
  "bases": [
    "gui.gift_system.requesters.base_requester.IGiftSystemRequester"
  ]
}

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._GiftSystemBaseRequester__invoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester", 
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

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._doExternalRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester", 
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

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._getInvokeDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.isProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.request

- Kind: method
- Signature: (self, eventIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventIds"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.IGiftSystemRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "destroy", 
    "isProcessing", 
    "request", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.requesters.base_requester.IGiftSystemRequester.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.IGiftSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.IGiftSystemRequester.isProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.IGiftSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.IGiftSystemRequester.request

- Kind: method
- Signature: (self, eventIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.IGiftSystemRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventIds"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.IGiftSystemRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.requesters.base_requester.IGiftSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/requesters/base_requester.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.requesters.base_requester.adisp_process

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

- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._GiftSystemBaseRequester__invoke (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._doExternalRequest (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._getInvokeDelay (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.destroy (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.isProcessing (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.request (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.stop (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester — INHERITS → gui.gift_system.requesters.base_requester.IGiftSystemRequester (Runtime class __bases__)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.IGiftSystemRequester.destroy (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.IGiftSystemRequester.isProcessing (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.IGiftSystemRequester.request (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester — DECLARES_METHOD → gui.gift_system.requesters.base_requester.IGiftSystemRequester.stop (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.requesters.base_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.gift_system.requesters.base_requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:29Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
