# data_structures runtime API

- Module: data_structures
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:57Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### data_structures

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DictObj", 
    "DynamicFactorCollectorKeyError", 
    "OrderedSet", 
    "PICKLER_PROTOCOL_METHODS", 
    "ParametrisedFactoryDefaultDict", 
    "SoftException", 
    "VariableState", 
    "absolute_import", 
    "defaultdict"
  ]
}

### data_structures.DictObj

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### data_structures.DynamicFactorCollectorKeyError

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

### data_structures.OrderedSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "add", 
    "clear", 
    "difference", 
    "difference_update", 
    "discard", 
    "insert", 
    "intersection", 
    "intersection_update", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.set"
  ]
}

### data_structures.OrderedSet.add

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.discard

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.insert

- Kind: method
- Signature: (self, pos, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.intersection

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.intersection_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.remove

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.symmetric_difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.symmetric_difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.union

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.OrderedSet.update

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "data_structures.OrderedSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/data_structures.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### data_structures.ParametrisedFactoryDefaultDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

### data_structures.SoftException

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

### data_structures.VariableState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_description"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### data_structures.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- data_structures.DictObj — INHERITS → __builtin__.dict (Runtime class __bases__)
- data_structures.DynamicFactorCollectorKeyError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.add (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.clear (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.difference (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.difference_update (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.discard (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.insert (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.intersection (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.intersection_update (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.remove (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.symmetric_difference (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.symmetric_difference_update (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.union (Runtime class dictionary)
- data_structures.OrderedSet — DECLARES_METHOD → data_structures.OrderedSet.update (Runtime class dictionary)
- data_structures.OrderedSet — INHERITS → __builtin__.set (Runtime class __bases__)
- data_structures.ParametrisedFactoryDefaultDict — INHERITS → collections.defaultdict (Runtime class __bases__)
- data_structures.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- data_structures.VariableState — INHERITS → __builtin__.object (Runtime class __bases__)
- data_structures.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:57Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
