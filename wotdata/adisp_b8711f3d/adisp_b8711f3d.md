# adisp runtime API

- Module: adisp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:52Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### adisp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "attribute_count": 2, 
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
  "attribute_count": 7, 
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
  "owner_class": "adisp.CallbackDispatcher"
}

### adisp.CallbackDispatcher.callback

- Kind: method
- Signature: (self, index, single, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "adisp.CallbackDispatcher"
}

### adisp.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### adisp.LOG_WRAPPED_CURRENT_EXCEPTION

- Kind: function
- Signature: (wrapperName, orgName, orgSource, orgLineno)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### adisp.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "callable": true
}

### adisp.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### adisp.doCall

- Kind: function
- Signature: (func, processor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### adisp.isAsync

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### adisp.partial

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

### adisp.wraps

- Kind: function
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

- 2026-12-12T22:37:14Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 8 relationships.
