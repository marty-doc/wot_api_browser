# Crypto.Cipher.blockalgo runtime API

- Module: Crypto.Cipher.blockalgo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:00Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### Crypto.Cipher.blockalgo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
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
  "attribute_count": 19, 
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
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._siv_ctr_cipher

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_PGP

- Kind: method
- Signature: (self, factory, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_ccm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_eax

- Kind: method
- Signature: (self, factory, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_gcm

- Kind: method
- Signature: (self, factory, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_siv

- Kind: method
- Signature: (self, factory, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.decrypt

- Kind: method
- Signature: (self, ciphertext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.decrypt_and_verify

- Kind: method
- Signature: (self, ciphertext, mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.digest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.encrypt

- Kind: method
- Signature: (self, plaintext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.encrypt_and_digest

- Kind: method
- Signature: (self, plaintext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.hexdigest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.hexverify

- Kind: method
- Signature: (self, hex_mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.update

- Kind: method
- Signature: (self, assoc_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.verify

- Kind: method
- Signature: (self, mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BytesIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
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
  "attribute_count": 6, 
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
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC"
}

### Crypto.Cipher.blockalgo._CBCMAC._ignite

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC"
}

### Crypto.Cipher.blockalgo._CBCMAC._update

- Kind: method
- Signature: (self, block_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC"
}

### Crypto.Cipher.blockalgo._GHASH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "Crypto.Cipher.blockalgo._GHASH"
}

### Crypto.Cipher.blockalgo._GHASH._update

- Kind: method
- Signature: (self, block_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._GHASH"
}

### Crypto.Cipher.blockalgo._GHASH.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._GHASH"
}

### Crypto.Cipher.blockalgo._S2V

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "Crypto.Cipher.blockalgo._S2V"
}

### Crypto.Cipher.blockalgo._S2V.derive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._S2V"
}

### Crypto.Cipher.blockalgo._S2V.new

- Kind: method
- Signature: (key, ciphermod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._S2V"
}

### Crypto.Cipher.blockalgo._S2V.update

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._S2V"
}

### Crypto.Cipher.blockalgo._SmoothMAC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC._digest

- Kind: method
- Signature: (self, left_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC._update

- Kind: method
- Signature: (self, data_block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.can_reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.digest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.get_len

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.zero_pad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._getParameter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.b

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.bchr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.bord

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.bstr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.bytes_to_long

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.long_to_bytes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.strxor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strxor(a:str, b:str) -> str

Return a XOR b.  Both a and b must have the same length.


Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.tobytes

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.tostr

- Kind: function
- Signature: (bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Cipher.blockalgo.unhexlify

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a2b_hex(hexstr) -> s; Binary data of hexadecimal representation.

hexstr must contain an even number of hex digits (upper or lower case).
This function is also available as "unhexlify()"

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:40:00Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 56 relationships.
