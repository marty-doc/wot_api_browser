# hashlib runtime API

- Module: hashlib
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:06Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### hashlib

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

hashlib module - A common interface to many hash functions.

new(name, string='') - returns a new hash object implementing the
                       given hash function; initializing the hash
                       using the given string data.

Named constructor functions are also available, these are much faster
than using new():

md5(), sha1(), sha224(), sha256(), sha384(), and sha512()

More algorithms may be available on your platform but the above are guaranteed
to exist.  See the algorithms_guaranteed and algorithms_available attributes
to find out what algorithm names can be passed to new().

NOTE: If you want the adler32 or crc32 hash functions they are available in
the zlib module.

Choose your hash function wisely.  Some have known collision weaknesses.
sha384 and sha512 will be slow on 32 bit platforms.

Hash objects have these methods:
 - update(arg): Update the hash object with the string arg. Repeated calls
                are equivalent to a single call with the concatenation of all
                the arguments.
 - digest():    Return the digest of the strings passed to the update() method
                so far. This may contain non-ASCII characters, including
                NUL bytes.
 - hexdigest(): Like digest() except the digest is returned as a string of
                double length, containing only hexadecimal digits.
 - copy():      Return a copy (clone) of the hash object. This can be used to
                efficiently compute the digests of strings that share a common
                initial substring.

For example, to obtain the digest of the string 'Nobody inspects the
spammish repetition':

    >>> import hashlib
    >>> m = hashlib.md5()
    >>> m.update("Nobody inspects")
    >>> m.update(" the spammish repetition")
    >>> m.digest()
    '\xbbd\x9c\x83\xdd\x1e\xa5\xc9\xd9\xde\xc9\xa1\x8d\xf0\xff\xe9'

More condensed:

    >>> hashlib.sha224("Nobody inspects the spammish repetition").hexdigest()
    'a4337bc45a8fc544c03f52dc550cd6e

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_hashlib", 
    "algorithms", 
    "algorithms_available", 
    "algorithms_guaranteed", 
    "md5", 
    "new", 
    "pbkdf2_hmac", 
    "sha1", 
    "sha224", 
    "sha256", 
    "sha384", 
    "sha512"
  ]
}

### hashlib.md5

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

### hashlib.new

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "string"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/hashlib.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hashlib.pbkdf2_hmac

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

### hashlib.sha1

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

### hashlib.sha224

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

### hashlib.sha256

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

### hashlib.sha384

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

### hashlib.sha512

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- hashlib — IMPORTS → _hashlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:06Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 1 relationships.
