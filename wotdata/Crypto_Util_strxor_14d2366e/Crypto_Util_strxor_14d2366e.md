# Crypto.Util.strxor runtime API

- Module: Crypto.Util.strxor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:07Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### Crypto.Util.strxor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "callable": true
}

### Crypto.Util.strxor.strxor_c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strxor_c(s:str, c:int) -> str

Return s XOR chr(c).  c must be in range(256).


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Util.strxor — IMPORTS → Crypto.Util._strxor (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:07Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
