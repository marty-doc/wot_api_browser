# Crypto.Util._strxor runtime API

- Module: Crypto.Util._strxor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:04Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### Crypto.Util._strxor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "strxor", 
    "strxor_c"
  ]
}

### Crypto.Util._strxor.strxor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strxor(a:str, b:str) -> str

Return a XOR b.  Both a and b must have the same length.


Attributes JSON:
{
  "callable": true
}

### Crypto.Util._strxor.strxor_c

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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:04Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
