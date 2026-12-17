# _hashlib runtime API

- Module: _hashlib
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:48Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### _hashlib

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "new", 
    "openssl_md5", 
    "openssl_md_meth_names", 
    "openssl_sha1", 
    "openssl_sha224", 
    "openssl_sha256", 
    "openssl_sha384", 
    "openssl_sha512", 
    "pbkdf2_hmac"
  ]
}

### _hashlib.new

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Return a new hash object using the named algorithm.
An optional string argument may be provided and will be
automatically hashed.

The MD5 and SHA1 algorithms are always supported.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Return a new hash object using the named algorithm.\nAn optional string argument may be provided and will be\nautomatically hashed.\n\nThe MD5 and SHA1 algorithms are always supported.\n", 
    "kind": "native_callable"
  }
}

### _hashlib.openssl_md5

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Returns a md5 hash object; optionally initialized with a string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Returns a md5 hash object; optionally initialized with a string", 
    "kind": "native_callable"
  }
}

### _hashlib.openssl_sha1

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Returns a sha1 hash object; optionally initialized with a string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Returns a sha1 hash object; optionally initialized with a string", 
    "kind": "native_callable"
  }
}

### _hashlib.openssl_sha224

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Returns a sha224 hash object; optionally initialized with a string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Returns a sha224 hash object; optionally initialized with a string", 
    "kind": "native_callable"
  }
}

### _hashlib.openssl_sha256

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Returns a sha256 hash object; optionally initialized with a string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Returns a sha256 hash object; optionally initialized with a string", 
    "kind": "native_callable"
  }
}

### _hashlib.openssl_sha384

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Returns a sha384 hash object; optionally initialized with a string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Returns a sha384 hash object; optionally initialized with a string", 
    "kind": "native_callable"
  }
}

### _hashlib.openssl_sha512

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Returns a sha512 hash object; optionally initialized with a string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Returns a sha512 hash object; optionally initialized with a string", 
    "kind": "native_callable"
  }
}

### _hashlib.pbkdf2_hmac

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pbkdf2_hmac(hash_name, password, salt, iterations, dklen=None) -> key

Password based key derivation function 2 (PKCS #5 v2.0) with HMAC as
pseudorandom function.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "pbkdf2_hmac(hash_name, password, salt, iterations, dklen=None) -> key\n\nPassword based key derivation function 2 (PKCS #5 v2.0) with HMAC as\npseudorandom function.", 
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

- 2026-12-17T11:45:48Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 0 relationships.
