# Crypto.Cipher.blockalgo runtime API

- Module: Crypto.Cipher.blockalgo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:48Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### Crypto.Cipher.blockalgo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BlockAlgo", 
    "BytesIO", 
    "CMAC", 
    "Counter", 
    "Crypto", 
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
    "_CBCMAC", 
    "_GHASH", 
    "_S2V", 
    "_SmoothMAC", 
    "_getParameter", 
    "b", 
    "bchr", 
    "bord", 
    "bstr", 
    "bytes_to_long", 
    "galois", 
    "long_to_bytes", 
    "strxor", 
    "sys", 
    "tobytes", 
    "tostr", 
    "unhexlify"
  ]
}

### Crypto.Cipher.blockalgo.BlockAlgo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_compute_mac", 
    "_siv_ctr_cipher", 
    "_start_PGP", 
    "_start_ccm", 
    "_start_eax", 
    "_start_gcm", 
    "_start_siv", 
    "decrypt", 
    "decrypt_and_verify", 
    "digest", 
    "encrypt", 
    "encrypt_and_digest", 
    "hexdigest", 
    "hexverify", 
    "update", 
    "verify"
  ], 
  "bases": []
}

### Crypto.Cipher.blockalgo.BlockAlgo._compute_mac

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo._siv_ctr_cipher

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_PGP

- Kind: method
- Signature: (self, factory, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factory", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_ccm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "assoc_len", 
      "msg_len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_eax

- Kind: method
- Signature: (self, factory, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factory", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_gcm

- Kind: method
- Signature: (self, factory, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factory", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_siv

- Kind: method
- Signature: (self, factory, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factory", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.decrypt

- Kind: method
- Signature: (self, ciphertext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ciphertext"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.decrypt_and_verify

- Kind: method
- Signature: (self, ciphertext, mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ciphertext", 
      "mac_tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.digest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.encrypt

- Kind: method
- Signature: (self, plaintext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plaintext"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.encrypt_and_digest

- Kind: method
- Signature: (self, plaintext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plaintext"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.hexdigest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.hexverify

- Kind: method
- Signature: (self, hex_mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hex_mac_tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.update

- Kind: method
- Signature: (self, assoc_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "assoc_data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BlockAlgo.verify

- Kind: method
- Signature: (self, mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mac_tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.BytesIO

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

### Crypto.Cipher.blockalgo.BytesIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.BytesIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO", 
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

### Crypto.Cipher.blockalgo.MODE_CBC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_CCM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_CFB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_CTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_EAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_ECB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_GCM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_OFB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_OPENPGP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_PGP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo.MODE_SIV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.blockalgo._CBCMAC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_digest", 
    "_ignite", 
    "_update"
  ], 
  "bases": [
    "Crypto.Hash.CMAC._SmoothMAC"
  ]
}

### Crypto.Cipher.blockalgo._CBCMAC._digest

- Kind: method
- Signature: (self, left_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "left_data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo._CBCMAC._ignite

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo._CBCMAC._update

- Kind: method
- Signature: (self, block_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block_data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo._GHASH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_digest", 
    "_update", 
    "copy"
  ], 
  "bases": [
    "Crypto.Hash.CMAC._SmoothMAC"
  ]
}

### Crypto.Cipher.blockalgo._GHASH._digest

- Kind: method
- Signature: (self, left_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._GHASH", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "left_data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo._GHASH._update

- Kind: method
- Signature: (self, block_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._GHASH", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block_data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo._GHASH.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._GHASH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo._S2V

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

### Crypto.Cipher.blockalgo._S2V._double

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._S2V", 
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

### Crypto.Cipher.blockalgo._S2V.derive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._S2V", 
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

### Crypto.Cipher.blockalgo._S2V.new

- Kind: method
- Signature: (key, ciphermod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._S2V", 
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

### Crypto.Cipher.blockalgo._S2V.update

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._S2V", 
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

### Crypto.Cipher.blockalgo._SmoothMAC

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

### Crypto.Cipher.blockalgo._SmoothMAC._deep_copy

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC", 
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

### Crypto.Cipher.blockalgo._SmoothMAC._digest

- Kind: method
- Signature: (self, left_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC", 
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

### Crypto.Cipher.blockalgo._SmoothMAC._update

- Kind: method
- Signature: (self, data_block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC", 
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

### Crypto.Cipher.blockalgo._SmoothMAC.can_reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC", 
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

### Crypto.Cipher.blockalgo._SmoothMAC.digest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC", 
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

### Crypto.Cipher.blockalgo._SmoothMAC.get_len

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC", 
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

### Crypto.Cipher.blockalgo._SmoothMAC.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC", 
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

### Crypto.Cipher.blockalgo._SmoothMAC.zero_pad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC", 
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

### Crypto.Cipher.blockalgo._getParameter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "name", 
      "index", 
      "args", 
      "kwargs", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/Crypto/Cipher/blockalgo.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Cipher.blockalgo.b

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

### Crypto.Cipher.blockalgo.bchr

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

### Crypto.Cipher.blockalgo.bord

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

### Crypto.Cipher.blockalgo.bstr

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

### Crypto.Cipher.blockalgo.bytes_to_long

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

### Crypto.Cipher.blockalgo.long_to_bytes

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

### Crypto.Cipher.blockalgo.strxor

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

### Crypto.Cipher.blockalgo.tobytes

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

### Crypto.Cipher.blockalgo.tostr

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

### Crypto.Cipher.blockalgo.unhexlify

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

- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo._compute_mac (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo._siv_ctr_cipher (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo._start_PGP (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo._start_ccm (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo._start_eax (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo._start_gcm (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo._start_siv (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.decrypt (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.decrypt_and_verify (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.encrypt (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.encrypt_and_digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.hexdigest (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.hexverify (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.update (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo — DECLARES_METHOD → Crypto.Cipher.blockalgo.BlockAlgo.verify (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.close (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.flush (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.isatty (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.next (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.read (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.readline (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.readlines (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.seek (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.tell (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.truncate (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.write (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO — DECLARES_METHOD → Crypto.Cipher.blockalgo.BytesIO.writelines (Runtime class dictionary)
- Crypto.Cipher.blockalgo._CBCMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._CBCMAC._digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo._CBCMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._CBCMAC._ignite (Runtime class dictionary)
- Crypto.Cipher.blockalgo._CBCMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._CBCMAC._update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._CBCMAC — INHERITS → Crypto.Hash.CMAC._SmoothMAC (Runtime class __bases__)
- Crypto.Cipher.blockalgo._GHASH — DECLARES_METHOD → Crypto.Cipher.blockalgo._GHASH._digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo._GHASH — DECLARES_METHOD → Crypto.Cipher.blockalgo._GHASH._update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._GHASH — DECLARES_METHOD → Crypto.Cipher.blockalgo._GHASH.copy (Runtime class dictionary)
- Crypto.Cipher.blockalgo._GHASH — INHERITS → Crypto.Hash.CMAC._SmoothMAC (Runtime class __bases__)
- Crypto.Cipher.blockalgo._S2V — DECLARES_METHOD → Crypto.Cipher.blockalgo._S2V._double (Runtime class dictionary)
- Crypto.Cipher.blockalgo._S2V — DECLARES_METHOD → Crypto.Cipher.blockalgo._S2V.derive (Runtime class dictionary)
- Crypto.Cipher.blockalgo._S2V — DECLARES_METHOD → Crypto.Cipher.blockalgo._S2V.new (Runtime class dictionary)
- Crypto.Cipher.blockalgo._S2V — DECLARES_METHOD → Crypto.Cipher.blockalgo._S2V.update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._S2V — INHERITS → __builtin__.object (Runtime class __bases__)
- Crypto.Cipher.blockalgo._SmoothMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._SmoothMAC._deep_copy (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._SmoothMAC._digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._SmoothMAC._update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._SmoothMAC.can_reduce (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._SmoothMAC.digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._SmoothMAC.get_len (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._SmoothMAC.update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC — DECLARES_METHOD → Crypto.Cipher.blockalgo._SmoothMAC.zero_pad (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC — INHERITS → __builtin__.object (Runtime class __bases__)
- Crypto.Cipher.blockalgo — IMPORTS → Crypto (Runtime module namespace reference)
- Crypto.Cipher.blockalgo — IMPORTS → Crypto.Hash.CMAC (Runtime module namespace reference)
- Crypto.Cipher.blockalgo — IMPORTS → Crypto.Util.Counter (Runtime module namespace reference)
- Crypto.Cipher.blockalgo — IMPORTS → Crypto.Util.galois (Runtime module namespace reference)
- Crypto.Cipher.blockalgo — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:48Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 56 relationships.
