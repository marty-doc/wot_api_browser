# Crypto.Util runtime API

- Module: Crypto.Util
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:52Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### Crypto.Util

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Counter", 
    "_number_new", 
    "cpuid", 
    "galois", 
    "number", 
    "py3compat", 
    "strxor"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Util — IMPORTS → Crypto.Util.Counter (Runtime module namespace reference)
- Crypto.Util — IMPORTS → Crypto.Util._number_new (Runtime module namespace reference)
- Crypto.Util — IMPORTS → Crypto.Util.cpuid (Runtime module namespace reference)
- Crypto.Util — IMPORTS → Crypto.Util.galois (Runtime module namespace reference)
- Crypto.Util — IMPORTS → Crypto.Util.number (Runtime module namespace reference)
- Crypto.Util — IMPORTS → Crypto.Util.py3compat (Runtime module namespace reference)
- Crypto.Util — IMPORTS → Crypto.Util.strxor (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:03Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 7 relationships.
