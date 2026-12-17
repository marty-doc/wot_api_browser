# Crypto.Cipher.AES runtime API

- Module: Crypto.Cipher.AES
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:48Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### Crypto.Cipher.AES

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AESCipher", 
    "MODE_CBC", 
    "MODE_CCM", 
    "MODE_CFB", 
    "MODE_CTR", 
    "MODE_EAX", 
    "MODE_ECB", 
    "MODE_GCM", 
    "MODE_OFB", 
    "MODE_OPENPGP", 
    "MODE_PGP", 
    "MODE_SIV", 
    "_AES", 
    "_AESNI", 
    "block_size", 
    "blockalgo", 
    "cpuid", 
    "key_size", 
    "new", 
    "sys"
  ]
}

### Crypto.Cipher.AES.AESCipher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Crypto.Cipher.blockalgo.BlockAlgo"
  ]
}

### Crypto.Cipher.AES.MODE_CBC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_CCM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_CFB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_CTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_EAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_ECB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_GCM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_OFB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_OPENPGP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_PGP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.MODE_SIV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES._AESNI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### Crypto.Cipher.AES.block_size

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.new

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/AES.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Cipher.AES.AESCipher — INHERITS → Crypto.Cipher.blockalgo.BlockAlgo (Runtime class __bases__)
- Crypto.Cipher.AES — IMPORTS → Crypto.Cipher._AES (Runtime module namespace reference)
- Crypto.Cipher.AES — IMPORTS → Crypto.Cipher.blockalgo (Runtime module namespace reference)
- Crypto.Cipher.AES — IMPORTS → Crypto.Util.cpuid (Runtime module namespace reference)
- Crypto.Cipher.AES — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:48Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 5 relationships.
