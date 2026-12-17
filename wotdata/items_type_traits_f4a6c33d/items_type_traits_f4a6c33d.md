# items.type_traits runtime API

- Module: items.type_traits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:40Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### items.type_traits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Any", 
    "Callable", 
    "DEFAULT_GETTERS", 
    "EQUAL_COMPARATORS", 
    "Math", 
    "Sequence", 
    "absolute_import", 
    "allowEqualNone", 
    "default", 
    "defaultGetter", 
    "equal", 
    "equalComparator", 
    "equalFloat", 
    "equalMatrix", 
    "equalSeq", 
    "equalString", 
    "equalVector2", 
    "equalVector3", 
    "equalVector4", 
    "unicode"
  ]
}

### items.type_traits.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### items.type_traits.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### items.type_traits.allowEqualNone

- Kind: function
- Signature: (eq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eq"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.type_traits.default

- Kind: function
- Signature: (tp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.type_traits.defaultGetter

- Kind: function
- Signature: (tp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.type_traits.equal

- Kind: function
- Signature: (lhs, rhs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhs", 
      "rhs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.type_traits.equalComparator

- Kind: function
- Signature: (tp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.type_traits.equalFloat

- Kind: function
- Signature: (lhs, rhs, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhs", 
      "rhs"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.type_traits.equalMatrix

- Kind: function
- Signature: (lhs, rhs, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhs", 
      "rhs"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.type_traits.equalSeq

- Kind: function
- Signature: (lhs, rhs, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhs", 
      "rhs"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.type_traits.equalString

- Kind: function
- Signature: (lhs, rhs, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhs", 
      "rhs"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.type_traits.equalVector2

- Kind: function
- Signature: (lhs, rhs, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhs", 
      "rhs"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.type_traits.equalVector3

- Kind: function
- Signature: (lhs, rhs, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhs", 
      "rhs"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.type_traits.equalVector4

- Kind: function
- Signature: (lhs, rhs, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhs", 
      "rhs"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/items/type_traits.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.type_traits.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.type_traits.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- items.type_traits.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- items.type_traits.Sequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- items.type_traits.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- items.type_traits.Sequence — INHERITS → typing.Container (Runtime class __bases__)
- items.type_traits.Sequence — INHERITS → typing.Iterable (Runtime class __bases__)
- items.type_traits.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- items.type_traits — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:40Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 8 relationships.
