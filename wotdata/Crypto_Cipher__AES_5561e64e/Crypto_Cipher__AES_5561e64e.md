# Crypto.Cipher._AES runtime API

- Module: Crypto.Cipher._AES
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:47Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### Crypto.Cipher._AES

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MODE_CBC", 
    "MODE_CFB", 
    "MODE_CTR", 
    "MODE_ECB", 
    "MODE_OFB", 
    "MODE_PGP", 
    "_AES", 
    "block_size", 
    "key_size", 
    "new"
  ]
}

### Crypto.Cipher._AES.MODE_CBC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher._AES.MODE_CFB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher._AES.MODE_CTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher._AES.MODE_ECB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher._AES.MODE_OFB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher._AES.MODE_PGP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher._AES._AES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "decrypt", 
    "encrypt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Crypto.Cipher._AES.block_size

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher._AES.key_size

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher._AES.new

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

new(key, [mode], [IV]): Return a new _AES encryption object.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "new(key, [mode], [IV]): Return a new _AES encryption object.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Cipher._AES._AES — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:47Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 1 relationships.
