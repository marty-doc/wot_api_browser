# future.builtins.newnext runtime API

- Module: future.builtins.newnext
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:30Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### future.builtins.newnext

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SENTINEL", 
    "_builtin_next", 
    "newnext"
  ]
}

### future.builtins.newnext._builtin_next

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

next(iterator[, default])

Return the next item from the iterator. If default is given and the iterator
is exhausted, it is returned instead of raising StopIteration.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "next(iterator[, default])\n\nReturn the next item from the iterator. If default is given and the iterator\nis exhausted, it is returned instead of raising StopIteration.", 
    "kind": "native_callable"
  }
}

### future.builtins.newnext.newnext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "iterator", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newnext.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:30Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
