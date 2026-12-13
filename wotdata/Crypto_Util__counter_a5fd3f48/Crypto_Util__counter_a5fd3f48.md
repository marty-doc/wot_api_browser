# Crypto.Util._counter runtime API

- Module: Crypto.Util._counter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:03Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### Crypto.Util._counter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CounterBE", 
    "CounterLE", 
    "_PCT_CTR_ABI_VERSION", 
    "_newBE", 
    "_newLE"
  ]
}

### Crypto.Util._counter.CounterBE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Counter (big endian)

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "next_value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Crypto.Util._counter.CounterLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Counter (little endian)

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "next_value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Crypto.Util._counter._PCT_CTR_ABI_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Util._counter._newBE

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util._counter._newLE

- Kind: function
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

- Crypto.Util._counter.CounterBE — INHERITS → __builtin__.object (Runtime class __bases__)
- Crypto.Util._counter.CounterLE — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:03Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
