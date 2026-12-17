# adisp runtime API

- Module: adisp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:40Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### adisp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AdispException", 
    "CLEAR_TRACE", 
    "CallbackDispatcher", 
    "LOG_ERROR", 
    "LOG_WRAPPED_CURRENT_EXCEPTION", 
    "SoftException", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "doCall", 
    "isAsync", 
    "os", 
    "partial", 
    "types", 
    "wraps"
  ]
}

### adisp.AdispException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### adisp.CLEAR_TRACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### adisp.CallbackDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "call", 
    "callback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### adisp.CallbackDispatcher.call

- Kind: method
- Signature: (self, callers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "adisp.CallbackDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### adisp.CallbackDispatcher.callback

- Kind: method
- Signature: (self, index, single, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "adisp.CallbackDispatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "single", 
      "arg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### adisp.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### adisp.LOG_WRAPPED_CURRENT_EXCEPTION

- Kind: function
- Signature: (wrapperName, orgName, orgSource, orgLineno)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "wrapperName", 
      "orgName", 
      "orgSource", 
      "orgLineno"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### adisp.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### adisp.adisp_async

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

### adisp.adisp_process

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

### adisp.doCall

- Kind: function
- Signature: (func, processor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "processor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### adisp.isAsync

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### adisp.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### adisp.wraps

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

- adisp.AdispException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- adisp.CallbackDispatcher — DECLARES_METHOD → adisp.CallbackDispatcher.call (Runtime class dictionary)
- adisp.CallbackDispatcher — DECLARES_METHOD → adisp.CallbackDispatcher.callback (Runtime class dictionary)
- adisp.CallbackDispatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- adisp.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- adisp.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- adisp — IMPORTS → os (Runtime module namespace reference)
- adisp — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:40Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 8 relationships.
