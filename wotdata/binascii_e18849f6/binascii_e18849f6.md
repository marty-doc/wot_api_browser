# binascii runtime API

- Module: binascii
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:18Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### binascii

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Conversion between binary data and ASCII

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Error", 
    "Incomplete", 
    "a2b_base64", 
    "a2b_hex", 
    "a2b_hqx", 
    "a2b_qp", 
    "a2b_uu", 
    "b2a_base64", 
    "b2a_hex", 
    "b2a_hqx", 
    "b2a_qp", 
    "b2a_uu", 
    "crc32", 
    "crc_hqx", 
    "hexlify", 
    "rlecode_hqx", 
    "rledecode_hqx", 
    "unhexlify"
  ]
}

### binascii.Error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### binascii.Incomplete

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### binascii.a2b_base64

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(ascii) -> bin. Decode a line of base64 data

Attributes JSON:
{
  "callable": true
}

### binascii.a2b_hex

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a2b_hex(hexstr) -> s; Binary data of hexadecimal representation.

hexstr must contain an even number of hex digits (upper or lower case).
This function is also available as "unhexlify()"

Attributes JSON:
{
  "callable": true
}

### binascii.a2b_hqx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ascii -> bin, done. Decode .hqx coding

Attributes JSON:
{
  "callable": true
}

### binascii.a2b_qp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Decode a string of qp-encoded data

Attributes JSON:
{
  "callable": true
}

### binascii.a2b_uu

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(ascii) -> bin. Decode a line of uuencoded data

Attributes JSON:
{
  "callable": true
}

### binascii.b2a_base64

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(bin) -> ascii. Base64-code line of data

Attributes JSON:
{
  "callable": true
}

### binascii.b2a_hex

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

b2a_hex(data) -> s; Hexadecimal representation of binary data.

This function is also available as "hexlify()".

Attributes JSON:
{
  "callable": true
}

### binascii.b2a_hqx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Encode .hqx data

Attributes JSON:
{
  "callable": true
}

### binascii.b2a_qp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

b2a_qp(data, quotetabs=0, istext=1, header=0) -> s; 
 Encode a string using quoted-printable encoding. 

On encoding, when istext is set, newlines are not encoded, and white 
space at end of lines is.  When istext is not set, \r and \n (CR/LF) are 
both encoded.  When quotetabs is set, space and tabs are encoded.

Attributes JSON:
{
  "callable": true
}

### binascii.b2a_uu

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(bin) -> ascii. Uuencode line of data

Attributes JSON:
{
  "callable": true
}

### binascii.crc32

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(data, oldcrc = 0) -> newcrc. Compute CRC-32 incrementally

Attributes JSON:
{
  "callable": true
}

### binascii.crc_hqx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(data, oldcrc) -> newcrc. Compute CRC-CCITT incrementally

Attributes JSON:
{
  "callable": true
}

### binascii.hexlify

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

b2a_hex(data) -> s; Hexadecimal representation of binary data.

This function is also available as "hexlify()".

Attributes JSON:
{
  "callable": true
}

### binascii.rlecode_hqx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Binhex RLE-code binary data

Attributes JSON:
{
  "callable": true
}

### binascii.rledecode_hqx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Decode hexbin RLE-coded string

Attributes JSON:
{
  "callable": true
}

### binascii.unhexlify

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

- binascii.Error — INHERITS → exceptions.Exception (Runtime class __bases__)
- binascii.Incomplete — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:18Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 2 relationships.
