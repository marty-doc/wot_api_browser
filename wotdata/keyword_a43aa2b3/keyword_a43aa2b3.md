# keyword runtime API

- Module: keyword
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:55Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### keyword

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "iskeyword", 
    "kwlist", 
    "main"
  ]
}

### keyword.iskeyword

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

x.__contains__(y) <==> y in x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "x.__contains__(y) <==> y in x.", 
    "kind": "native_callable"
  }
}

### keyword.main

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
    "filename": "scripts/common/Lib/keyword.py", 
    "first_line": 53, 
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

- 2026-12-17T12:58:55Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
