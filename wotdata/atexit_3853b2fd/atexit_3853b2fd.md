# atexit runtime API

- Module: atexit
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:36Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### atexit

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_exithandlers", 
    "_run_exitfuncs", 
    "register", 
    "sys"
  ]
}

### atexit._run_exitfuncs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/atexit.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### atexit.register

- Kind: function
- Signature: (func, *targs, **kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/atexit.py", 
    "first_line": 37, 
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

- atexit — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:36Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
