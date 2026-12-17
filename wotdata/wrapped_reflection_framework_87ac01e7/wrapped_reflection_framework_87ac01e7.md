# wrapped_reflection_framework runtime API

- Module: wrapped_reflection_framework
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:57Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### wrapped_reflection_framework

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IS_UE_EDITOR", 
    "ReflectionMetaclass", 
    "absolute_import", 
    "contextmanager", 
    "namedtuple", 
    "notifyPropertiesReset", 
    "reflectedNamedTuple"
  ]
}

### wrapped_reflection_framework.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wrapped_reflection_framework.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wrapped_reflection_framework.contextmanager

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
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wrapped_reflection_framework.namedtuple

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

### wrapped_reflection_framework.notifyPropertiesReset

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### wrapped_reflection_framework.reflectedNamedTuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- wrapped_reflection_framework.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:57Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 1 relationships.
