# Crypto.Util._cpuid runtime API

- Module: Crypto.Util._cpuid
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:51Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### Crypto.Util._cpuid

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "have_aes_ni"
  ]
}

### Crypto.Util._cpuid.have_aes_ni

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

have_aes_ni() -> bool

Return whether AES-NI instructions are available.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "have_aes_ni() -> bool\n\nReturn whether AES-NI instructions are available.\n", 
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

- 2026-12-17T11:59:51Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 0 relationships.
