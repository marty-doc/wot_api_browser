# py2to3.backport.inspect runtime API

- Module: py2to3.backport.inspect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:31Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### py2to3.backport.inspect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PY3", 
    "_joinseq", 
    "_strseq", 
    "absolute_import", 
    "formatargspec", 
    "getargspec", 
    "inspect", 
    "lmap"
  ]
}

### py2to3.backport.inspect.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### py2to3.backport.inspect._joinseq

- Kind: function
- Signature: (seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### py2to3.backport.inspect._strseq

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "obj", 
      "convert", 
      "join"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### py2to3.backport.inspect.formatargspec

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "args", 
      "varargs", 
      "varkw", 
      "defaults", 
      "kwonlyargs", 
      "kwonlydefaults", 
      "annotations", 
      "formatarg", 
      "formatvarargs", 
      "formatvarkw", 
      "formatvalue", 
      "join"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### py2to3.backport.inspect.getargspec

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### py2to3.backport.inspect.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- py2to3.backport.inspect — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:31Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 1 relationships.
