# Crypto.Util._galois runtime API

- Module: Crypto.Util._galois
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:51Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### Crypto.Util._galois

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ghash", 
    "ghash_expand"
  ]
}

### Crypto.Util._galois.ghash

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ghash(data:str, y:str, exp_key:str) -> str

Return a GHASH.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ghash(data:str, y:str, exp_key:str) -> str\n\nReturn a GHASH.\n", 
    "kind": "native_callable"
  }
}

### Crypto.Util._galois.ghash_expand

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ghash_expand(h:str) -> str

Return an expanded GHASH key.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ghash_expand(h:str) -> str\n\nReturn an expanded GHASH key.\n", 
    "kind": "native_callable"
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

- 2026-12-17T11:59:51Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
