# varint runtime API

- Module: varint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:20Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### varint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FastBytesIO", 
    "_read_one", 
    "absolute_import", 
    "decode_bytes", 
    "decode_stream", 
    "decode_zigzag", 
    "encode", 
    "encode_zigzag64", 
    "packByte", 
    "unpackByte"
  ]
}

### varint.FastBytesIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true
}

### varint._read_one

- Kind: function
- Signature: (stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### varint.decode_bytes

- Kind: function
- Signature: (buf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### varint.decode_stream

- Kind: function
- Signature: (stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### varint.decode_zigzag

- Kind: function
- Signature: (n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### varint.encode

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### varint.encode_zigzag64

- Kind: function
- Signature: (n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### varint.packByte

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### varint.unpackByte

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:20Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 0 relationships.
