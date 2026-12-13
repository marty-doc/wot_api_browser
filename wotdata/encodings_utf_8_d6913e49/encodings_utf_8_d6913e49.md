# encodings.utf_8 runtime API

- Module: encodings.utf_8
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:07Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### encodings.utf_8

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IncrementalDecoder", 
    "IncrementalEncoder", 
    "StreamReader", 
    "StreamWriter", 
    "codecs", 
    "decode", 
    "encode", 
    "getregentry"
  ]
}

### encodings.utf_8.IncrementalDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_buffer_decode"
  ], 
  "bases": [
    "codecs.BufferedIncrementalDecoder"
  ]
}

### encodings.utf_8.IncrementalDecoder._buffer_decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_8.IncrementalDecoder"
}

### encodings.utf_8.IncrementalEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "encode"
  ], 
  "bases": [
    "codecs.IncrementalEncoder"
  ]
}

### encodings.utf_8.IncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_8.IncrementalEncoder"
}

### encodings.utf_8.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "decode"
  ], 
  "bases": [
    "codecs.StreamReader"
  ]
}

### encodings.utf_8.StreamReader.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_8.StreamReader"
}

### encodings.utf_8.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "encode"
  ], 
  "bases": [
    "codecs.StreamWriter"
  ]
}

### encodings.utf_8.StreamWriter.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_8.StreamWriter"
}

### encodings.utf_8.decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### encodings.utf_8.encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### encodings.utf_8.getregentry

- Kind: function
- Signature: ()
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

- encodings.utf_8.IncrementalDecoder — DECLARES_METHOD → encodings.utf_8.IncrementalDecoder._buffer_decode (Runtime class dictionary)
- encodings.utf_8.IncrementalDecoder — INHERITS → codecs.BufferedIncrementalDecoder (Runtime class __bases__)
- encodings.utf_8.IncrementalEncoder — DECLARES_METHOD → encodings.utf_8.IncrementalEncoder.encode (Runtime class dictionary)
- encodings.utf_8.IncrementalEncoder — INHERITS → codecs.IncrementalEncoder (Runtime class __bases__)
- encodings.utf_8.StreamReader — DECLARES_METHOD → encodings.utf_8.StreamReader.decode (Runtime class dictionary)
- encodings.utf_8.StreamReader — INHERITS → codecs.StreamReader (Runtime class __bases__)
- encodings.utf_8.StreamWriter — DECLARES_METHOD → encodings.utf_8.StreamWriter.encode (Runtime class dictionary)
- encodings.utf_8.StreamWriter — INHERITS → codecs.StreamWriter (Runtime class __bases__)
- encodings.utf_8 — IMPORTS → codecs (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:21Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
