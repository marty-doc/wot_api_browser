# WeakMixin runtime API

- Module: WeakMixin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:21Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### WeakMixin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Tapped", 
    "WeakMixin", 
    "absolute_import", 
    "getmodule", 
    "viewitems", 
    "weakref"
  ]
}

### WeakMixin.Tapped

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "tap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WeakMixin.Tapped.tap

- Kind: method
- Signature: (self, *appliers, **props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "WeakMixin.Tapped", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/WeakMixin.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### WeakMixin.WeakMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### WeakMixin.getmodule

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "object", 
      "_filename"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### WeakMixin.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- WeakMixin.Tapped — DECLARES_METHOD → WeakMixin.Tapped.tap (Runtime class dictionary)
- WeakMixin.Tapped — INHERITS → __builtin__.object (Runtime class __bases__)
- WeakMixin.WeakMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- WeakMixin — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:21Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
