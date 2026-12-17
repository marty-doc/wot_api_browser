# Crypto.Hash.CMAC runtime API

- Module: Crypto.Hash.CMAC
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:49Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### Crypto.Hash.CMAC

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BytesIO", 
    "CMAC", 
    "_SmoothMAC", 
    "_shift_bytes", 
    "b", 
    "bchr", 
    "bord", 
    "bstr", 
    "bytes_to_long", 
    "digest_size", 
    "long_to_bytes", 
    "new", 
    "strxor", 
    "sys", 
    "tobytes", 
    "tostr", 
    "unhexlify"
  ]
}

### Crypto.Hash.CMAC.BytesIO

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

### Crypto.Hash.CMAC.BytesIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.BytesIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO", 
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

### Crypto.Hash.CMAC.CMAC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_digest", 
    "_update", 
    "copy", 
    "digest", 
    "digest_size", 
    "hexdigest", 
    "hexverify", 
    "update", 
    "verify"
  ], 
  "bases": [
    "Crypto.Hash.CMAC._SmoothMAC"
  ]
}

### Crypto.Hash.CMAC.CMAC._digest

- Kind: method
- Signature: (self, last_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last_data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.CMAC._update

- Kind: method
- Signature: (self, data_block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data_block"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.CMAC.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.CMAC.digest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.CMAC.hexdigest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.CMAC.hexverify

- Kind: method
- Signature: (self, hex_mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hex_mac_tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.CMAC.update

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.CMAC.verify

- Kind: method
- Signature: (self, mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mac_tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._SmoothMAC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_deep_copy", 
    "_digest", 
    "_update", 
    "can_reduce", 
    "digest", 
    "get_len", 
    "update", 
    "zero_pad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Crypto.Hash.CMAC._SmoothMAC._deep_copy

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._SmoothMAC._digest

- Kind: method
- Signature: (self, left_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "left_data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._SmoothMAC._update

- Kind: method
- Signature: (self, data_block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data_block"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._SmoothMAC.can_reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._SmoothMAC.digest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._SmoothMAC.get_len

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._SmoothMAC.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._SmoothMAC.zero_pad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC._shift_bytes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bs", 
      "xor_lsb"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.b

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

### Crypto.Hash.CMAC.bchr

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

### Crypto.Hash.CMAC.bord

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

### Crypto.Hash.CMAC.bstr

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

### Crypto.Hash.CMAC.bytes_to_long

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

### Crypto.Hash.CMAC.digest_size

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### Crypto.Hash.CMAC.long_to_bytes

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

### Crypto.Hash.CMAC.new

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "msg", 
      "ciphermod"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/Crypto/Hash/CMAC.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Hash.CMAC.strxor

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

### Crypto.Hash.CMAC.tobytes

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

### Crypto.Hash.CMAC.tostr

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

### Crypto.Hash.CMAC.unhexlify

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a2b_hex(hexstr) -> s; Binary data of hexadecimal representation.

hexstr must contain an even number of hex digits (upper or lower case).
This function is also available as "unhexlify()"

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a2b_hex(hexstr) -> s; Binary data of hexadecimal representation.\n\nhexstr must contain an even number of hex digits (upper or lower case).\nThis function is also available as \"unhexlify()\"", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.close (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.flush (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.isatty (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.next (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.read (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.readline (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.readlines (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.seek (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.tell (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.truncate (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.write (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO — DECLARES_METHOD → Crypto.Hash.CMAC.BytesIO.writelines (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — DECLARES_METHOD → Crypto.Hash.CMAC.CMAC._digest (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — DECLARES_METHOD → Crypto.Hash.CMAC.CMAC._update (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — DECLARES_METHOD → Crypto.Hash.CMAC.CMAC.copy (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — DECLARES_METHOD → Crypto.Hash.CMAC.CMAC.digest (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — DECLARES_METHOD → Crypto.Hash.CMAC.CMAC.hexdigest (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — DECLARES_METHOD → Crypto.Hash.CMAC.CMAC.hexverify (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — DECLARES_METHOD → Crypto.Hash.CMAC.CMAC.update (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — DECLARES_METHOD → Crypto.Hash.CMAC.CMAC.verify (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC — INHERITS → Crypto.Hash.CMAC._SmoothMAC (Runtime class __bases__)
- Crypto.Hash.CMAC._SmoothMAC — DECLARES_METHOD → Crypto.Hash.CMAC._SmoothMAC._deep_copy (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC — DECLARES_METHOD → Crypto.Hash.CMAC._SmoothMAC._digest (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC — DECLARES_METHOD → Crypto.Hash.CMAC._SmoothMAC._update (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC — DECLARES_METHOD → Crypto.Hash.CMAC._SmoothMAC.can_reduce (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC — DECLARES_METHOD → Crypto.Hash.CMAC._SmoothMAC.digest (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC — DECLARES_METHOD → Crypto.Hash.CMAC._SmoothMAC.get_len (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC — DECLARES_METHOD → Crypto.Hash.CMAC._SmoothMAC.update (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC — DECLARES_METHOD → Crypto.Hash.CMAC._SmoothMAC.zero_pad (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC — INHERITS → __builtin__.object (Runtime class __bases__)
- Crypto.Hash.CMAC — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:49Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 32 relationships.
