# future.types.newlist runtime API

- Module: future.types.newlist
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:38Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### future.types.newlist

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseNewList", 
    "_builtin_list", 
    "copy", 
    "newlist", 
    "newobject", 
    "sys", 
    "ver", 
    "with_metaclass"
  ]
}

### future.types.newlist.BaseNewList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### future.types.newlist._builtin_list

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

list() -> new empty list
list(iterable) -> new list initialized from iterable's items

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "append", 
    "count", 
    "extend", 
    "index", 
    "insert", 
    "pop", 
    "remove", 
    "reverse", 
    "sort"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newlist.newlist

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "copy"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### future.types.newlist.newlist.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newlist.newlist", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newlist.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newlist.newlist.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newlist.newlist", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newlist.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newlist.newobject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newlist.newobject.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newlist.newobject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newobject.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newlist.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 7, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.types.newlist.BaseNewList — INHERITS → __builtin__.type (Runtime class __bases__)
- future.types.newlist._builtin_list — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newlist.newlist — DECLARES_METHOD → future.types.newlist.newlist.clear (Runtime class dictionary)
- future.types.newlist.newlist — DECLARES_METHOD → future.types.newlist.newlist.copy (Runtime class dictionary)
- future.types.newlist.newlist — INHERITS → __builtin__.list (Runtime class __bases__)
- future.types.newlist.newobject — DECLARES_METHOD → future.types.newlist.newobject.next (Runtime class dictionary)
- future.types.newlist.newobject — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newlist — IMPORTS → copy (Runtime module namespace reference)
- future.types.newlist — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:38Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
