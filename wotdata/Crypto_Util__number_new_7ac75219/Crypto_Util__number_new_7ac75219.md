# Crypto.Util._number_new runtime API

- Module: Crypto.Util._number_new
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:53Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### Crypto.Util._number_new

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ceil_div", 
    "ceil_shift", 
    "exact_div", 
    "exact_log2", 
    "floor_div", 
    "sys"
  ]
}

### Crypto.Util._number_new.ceil_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util._number_new.ceil_shift

- Kind: function
- Signature: (n, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util._number_new.exact_div

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util._number_new.exact_log2

- Kind: function
- Signature: (num)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util._number_new.floor_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Util._number_new — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:04Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 1 relationships.
