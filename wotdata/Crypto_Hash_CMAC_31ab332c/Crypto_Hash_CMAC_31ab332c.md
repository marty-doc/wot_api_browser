# Crypto.Hash.CMAC runtime API

- Module: Crypto.Hash.CMAC
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:01Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### Crypto.Hash.CMAC

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### Crypto.Hash.CMAC.BytesIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.CMAC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC._update

- Kind: method
- Signature: (self, data_block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.digest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.hexdigest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.hexverify

- Kind: method
- Signature: (self, hex_mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.update

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.verify

- Kind: method
- Signature: (self, mac_tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC._SmoothMAC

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

### Crypto.Hash.CMAC._SmoothMAC._deep_copy

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC._digest

- Kind: method
- Signature: (self, left_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC._update

- Kind: method
- Signature: (self, data_block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.can_reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.digest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.get_len

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.zero_pad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._shift_bytes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.b

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.bchr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.bord

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.bstr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.bytes_to_long

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### Crypto.Hash.CMAC.new

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.strxor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strxor(a:str, b:str) -> str

Return a XOR b.  Both a and b must have the same length.


Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.tobytes

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.tostr

- Kind: function
- Signature: (bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.CMAC.unhexlify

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

- 2026-12-12T22:40:01Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 32 relationships.
