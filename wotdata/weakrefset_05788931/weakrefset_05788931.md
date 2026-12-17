# _weakrefset runtime API

- Module: _weakrefset
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:55Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### _weakrefset

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "WeakSet", 
    "_IterationGuard", 
    "ref"
  ]
}

### _weakrefset.WeakSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_commit_removals", 
    "add", 
    "clear", 
    "copy", 
    "difference", 
    "difference_update", 
    "discard", 
    "intersection", 
    "intersection_update", 
    "isdisjoint", 
    "issubset", 
    "issuperset", 
    "pop", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _weakrefset.WeakSet._commit_removals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.add

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.discard

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.intersection

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.intersection_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.isdisjoint

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.issubset

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.issuperset

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.remove

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.symmetric_difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.symmetric_difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.union

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset.WeakSet.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_weakrefset.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### _weakrefset._IterationGuard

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

### _weakrefset.ref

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet._commit_removals (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.add (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.clear (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.copy (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.difference (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.difference_update (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.discard (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.intersection (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.intersection_update (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.isdisjoint (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.issubset (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.issuperset (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.pop (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.remove (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.symmetric_difference (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.symmetric_difference_update (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.union (Runtime class dictionary)
- _weakrefset.WeakSet — DECLARES_METHOD → _weakrefset.WeakSet.update (Runtime class dictionary)
- _weakrefset.WeakSet — INHERITS → __builtin__.object (Runtime class __bases__)
- _weakrefset._IterationGuard — INHERITS → __builtin__.object (Runtime class __bases__)
- _weakrefset.ref — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:55Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
