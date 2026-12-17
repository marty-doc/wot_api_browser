# disjoint_set runtime API

- Module: disjoint_set
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:06Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### disjoint_set

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DisjointSet", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing", 
    "viewvalues"
  ]
}

### disjoint_set.DisjointSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "add", 
    "clear", 
    "fromIterables", 
    "getRoot", 
    "getSubset", 
    "inSameSubset", 
    "nsubsets", 
    "subsets", 
    "union"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### disjoint_set.DisjointSet.add

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/disjoint_set.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### disjoint_set.DisjointSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/disjoint_set.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### disjoint_set.DisjointSet.fromIterables

- Kind: method
- Signature: (cls, iterables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "iterables"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/disjoint_set.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### disjoint_set.DisjointSet.getRoot

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/disjoint_set.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### disjoint_set.DisjointSet.getSubset

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "element"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/disjoint_set.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### disjoint_set.DisjointSet.inSameSubset

- Kind: method
- Signature: (self, elementA, elementB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "elementA", 
      "elementB"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/disjoint_set.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### disjoint_set.DisjointSet.nsubsets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.subsets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.union

- Kind: method
- Signature: (self, elementA, elementB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "elementA", 
      "elementB"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/disjoint_set.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### disjoint_set._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### disjoint_set.viewvalues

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
    "first_line": 296, 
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

- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.add (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.clear (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.fromIterables (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.getRoot (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.getSubset (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.inSameSubset (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.union (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_PROPERTY → disjoint_set.DisjointSet.nsubsets (Runtime property descriptor)
- disjoint_set.DisjointSet — DECLARES_PROPERTY → disjoint_set.DisjointSet.subsets (Runtime property descriptor)
- disjoint_set.DisjointSet — INHERITS → __builtin__.object (Runtime class __bases__)
- disjoint_set — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- disjoint_set — IMPORTS → logging (Runtime module namespace reference)
- disjoint_set — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:06Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
