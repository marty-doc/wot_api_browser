# Crypto.Util._counter runtime API

- Module: Crypto.Util._counter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:51Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### Crypto.Util._counter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 1, 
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
  "attribute_count": 1, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### Crypto.Util._counter._newLE

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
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

- 2026-12-17T11:59:51Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
