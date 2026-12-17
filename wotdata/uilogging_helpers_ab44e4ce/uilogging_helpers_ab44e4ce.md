# uilogging.helpers runtime API

- Module: uilogging.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:59Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### uilogging.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BigWorld", 
    "_LazyLoggerDescriptor", 
    "absolute_import", 
    "getClientPeripheryID", 
    "getClientSessionID", 
    "lazyUILogger", 
    "typing"
  ]
}

### uilogging.helpers._LazyLoggerDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LazyLoggerDescriptor__args", 
    "_LazyLoggerDescriptor__class", 
    "_LazyLoggerDescriptor__instance", 
    "_LazyLoggerDescriptor__kwargs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.helpers.getClientPeripheryID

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
    "filename": "scripts/client/uilogging/helpers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.helpers.getClientSessionID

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
    "filename": "scripts/client/uilogging/helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.helpers.lazyUILogger

- Kind: function
- Signature: (class_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "class_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.helpers._LazyLoggerDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- uilogging.helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:59Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
