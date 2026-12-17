# future.builtins.iterators runtime API

- Module: future.builtins.iterators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:29Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### future.builtins.iterators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "absolute_import", 
    "division", 
    "filter", 
    "itertools", 
    "map", 
    "print_function", 
    "range", 
    "utils", 
    "zip"
  ]
}

### future.builtins.iterators.filter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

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

### future.builtins.iterators.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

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

### future.builtins.iterators.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### future.builtins.iterators.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.iterators.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.iterators.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.iterators.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.iterators.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.iterators.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.iterators.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.iterators.range"
}

### future.builtins.iterators.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.iterators.range"
}

### future.builtins.iterators.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.iterators.range"
}

### future.builtins.iterators.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.builtins.iterators.filter — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins.iterators.map — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins.iterators.range — DECLARES_METHOD → future.builtins.iterators.range._newrange__getitem_slice (Runtime class dictionary)
- future.builtins.iterators.range — DECLARES_METHOD → future.builtins.iterators.range.count (Runtime class dictionary)
- future.builtins.iterators.range — DECLARES_METHOD → future.builtins.iterators.range.index (Runtime class dictionary)
- future.builtins.iterators.range — DECLARES_PROPERTY → future.builtins.iterators.range.start (Runtime property descriptor)
- future.builtins.iterators.range — DECLARES_PROPERTY → future.builtins.iterators.range.step (Runtime property descriptor)
- future.builtins.iterators.range — DECLARES_PROPERTY → future.builtins.iterators.range.stop (Runtime property descriptor)
- future.builtins.iterators.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- future.builtins.iterators.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins.iterators — IMPORTS → future.utils (Runtime module namespace reference)
- future.builtins.iterators — IMPORTS → itertools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:29Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
