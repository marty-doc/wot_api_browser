# Crypto.Util.strxor runtime API

- Module: Crypto.Util.strxor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:53Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### Crypto.Util.strxor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_strxor", 
    "strxor", 
    "strxor_c"
  ]
}

### Crypto.Util.strxor.strxor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strxor(a:str, b:str) -> str

Return a XOR b.  Both a and b must have the same length.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "strxor(a:str, b:str) -> str\n\nReturn a XOR b.  Both a and b must have the same length.\n", 
    "kind": "native_callable"
  }
}

### Crypto.Util.strxor.strxor_c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strxor_c(s:str, c:int) -> str

Return s XOR chr(c).  c must be in range(256).


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "strxor_c(s:str, c:int) -> str\n\nReturn s XOR chr(c).  c must be in range(256).\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Util.strxor — IMPORTS → Crypto.Util._strxor (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:53Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
