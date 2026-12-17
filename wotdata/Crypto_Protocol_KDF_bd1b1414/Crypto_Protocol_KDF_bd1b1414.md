# Crypto.Protocol.KDF runtime API

- Module: Crypto.Protocol.KDF
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:50Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### Crypto.Protocol.KDF

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BytesIO", 
    "CMAC", 
    "HMAC", 
    "PBKDF1", 
    "PBKDF2", 
    "SHA1", 
    "_S2V", 
    "b", 
    "bchr", 
    "bord", 
    "bstr", 
    "bytes_to_long", 
    "long_to_bytes", 
    "math", 
    "struct", 
    "strxor", 
    "sys", 
    "tobytes", 
    "tostr"
  ]
}

### Crypto.Protocol.KDF.BytesIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "close", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "seek", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### Crypto.Protocol.KDF.BytesIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "length"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizehint"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.BytesIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.PBKDF1

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "password", 
      "salt", 
      "dkLen", 
      "count", 
      "hashAlgo"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1000", 
      ""
    ], 
    "filename": "scripts/common/Lib/Crypto/Protocol/KDF.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.PBKDF2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "password", 
      "salt", 
      "dkLen", 
      "count", 
      "prf"
    ], 
    "code_flags": 67, 
    "defaults": [
      "16", 
      "1000", 
      ""
    ], 
    "filename": "scripts/common/Lib/Crypto/Protocol/KDF.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF._S2V

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_double", 
    "derive", 
    "new", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Crypto.Protocol.KDF._S2V._double

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF._S2V", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Protocol/KDF.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF._S2V.derive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF._S2V", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Protocol/KDF.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF._S2V.new

- Kind: method
- Signature: (key, ciphermod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF._S2V", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "ciphermod"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Protocol/KDF.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF._S2V.update

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Protocol.KDF._S2V", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Protocol/KDF.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.b

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.bchr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.bord

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.bstr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.bytes_to_long

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/number.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.long_to_bytes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "n", 
      "blocksize"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/Crypto/Util/number.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.strxor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strxor(a:str, b:str) -> str

Return a XOR b.  Both a and b must have the same length.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "strxor(a:str, b:str) -> str\n\nReturn a XOR b.  Both a and b must have the same length.\n", 
    "kind": "native_callable"
  }
}

### Crypto.Protocol.KDF.tobytes

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Protocol.KDF.tostr

- Kind: function
- Signature: (bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.close (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.flush (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.isatty (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.next (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.read (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.readline (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.readlines (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.seek (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.tell (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.truncate (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.write (Runtime class dictionary)
- Crypto.Protocol.KDF.BytesIO — DECLARES_METHOD → Crypto.Protocol.KDF.BytesIO.writelines (Runtime class dictionary)
- Crypto.Protocol.KDF._S2V — DECLARES_METHOD → Crypto.Protocol.KDF._S2V._double (Runtime class dictionary)
- Crypto.Protocol.KDF._S2V — DECLARES_METHOD → Crypto.Protocol.KDF._S2V.derive (Runtime class dictionary)
- Crypto.Protocol.KDF._S2V — DECLARES_METHOD → Crypto.Protocol.KDF._S2V.new (Runtime class dictionary)
- Crypto.Protocol.KDF._S2V — DECLARES_METHOD → Crypto.Protocol.KDF._S2V.update (Runtime class dictionary)
- Crypto.Protocol.KDF._S2V — INHERITS → __builtin__.object (Runtime class __bases__)
- Crypto.Protocol.KDF — IMPORTS → Crypto.Hash.CMAC (Runtime module namespace reference)
- Crypto.Protocol.KDF — IMPORTS → Crypto.Hash.HMAC (Runtime module namespace reference)
- Crypto.Protocol.KDF — IMPORTS → Crypto.Hash.SHA1 (Runtime module namespace reference)
- Crypto.Protocol.KDF — IMPORTS → math (Runtime module namespace reference)
- Crypto.Protocol.KDF — IMPORTS → struct (Runtime module namespace reference)
- Crypto.Protocol.KDF — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:50Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 24 relationships.
