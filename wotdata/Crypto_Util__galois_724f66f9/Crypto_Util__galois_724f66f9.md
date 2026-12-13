# Crypto.Util._galois runtime API

- Module: Crypto.Util._galois
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:53Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### Crypto.Util._galois

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "callable": true
}

### Crypto.Util._galois.ghash_expand

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ghash_expand(h:str) -> str

Return an expanded GHASH key.


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:04Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
