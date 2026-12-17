# past.utils runtime API

- Module: past.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:11Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### past.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PY2", 
    "PY3", 
    "PYPY", 
    "native", 
    "numbers", 
    "old_div", 
    "sys", 
    "with_metaclass"
  ]
}

### past.utils.PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.utils.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.utils.PYPY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.utils.native

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### past.utils.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### past.utils.with_metaclass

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
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 24, 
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

- past.utils — IMPORTS → numbers (Runtime module namespace reference)
- past.utils — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:11Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 2 relationships.
