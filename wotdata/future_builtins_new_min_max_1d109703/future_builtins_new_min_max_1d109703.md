# future.builtins.new_min_max runtime API

- Module: future.builtins.new_min_max
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:29Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### future.builtins.new_min_max

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SENTINEL", 
    "_builtin_max", 
    "_builtin_min", 
    "itertools", 
    "new_min_max", 
    "newmax", 
    "newmin", 
    "utils"
  ]
}

### future.builtins.new_min_max._builtin_max

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

max(iterable[, key=func]) -> value
max(a, b, c, ...[, key=func]) -> value

With a single iterable argument, return its largest item.
With two or more arguments, return the largest argument.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "max(iterable[, key=func]) -> value\nmax(a, b, c, ...[, key=func]) -> value\n\nWith a single iterable argument, return its largest item.\nWith two or more arguments, return the largest argument.", 
    "kind": "native_callable"
  }
}

### future.builtins.new_min_max._builtin_min

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

min(iterable[, key=func]) -> value
min(a, b, c, ...[, key=func]) -> value

With a single iterable argument, return its smallest item.
With two or more arguments, return the smallest argument.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "min(iterable[, key=func]) -> value\nmin(a, b, c, ...[, key=func]) -> value\n\nWith a single iterable argument, return its smallest item.\nWith two or more arguments, return the smallest argument.", 
    "kind": "native_callable"
  }
}

### future.builtins.new_min_max.new_min_max

- Kind: function
- Signature: (_builtin_func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_builtin_func"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/new_min_max.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.new_min_max.newmax

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/new_min_max.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.new_min_max.newmin

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/new_min_max.py", 
    "first_line": 12, 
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

- future.builtins.new_min_max — IMPORTS → future.utils (Runtime module namespace reference)
- future.builtins.new_min_max — IMPORTS → itertools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:29Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
