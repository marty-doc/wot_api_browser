# encodings.utf_32 runtime API

- Module: encodings.utf_32
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:07Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### encodings.utf_32

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IncrementalDecoder", 
    "IncrementalEncoder", 
    "StreamReader", 
    "StreamWriter", 
    "codecs", 
    "decode", 
    "encode", 
    "getregentry", 
    "sys"
  ]
}

### encodings.utf_32.IncrementalDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_buffer_decode", 
    "getstate", 
    "reset", 
    "setstate"
  ], 
  "bases": [
    "codecs.BufferedIncrementalDecoder"
  ]
}

### encodings.utf_32.IncrementalDecoder._buffer_decode

- Kind: method
- Signature: (self, input, errors, final)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalDecoder"
}

### encodings.utf_32.IncrementalDecoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalDecoder"
}

### encodings.utf_32.IncrementalDecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalDecoder"
}

### encodings.utf_32.IncrementalDecoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalDecoder"
}

### encodings.utf_32.IncrementalEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "encode", 
    "getstate", 
    "reset", 
    "setstate"
  ], 
  "bases": [
    "codecs.IncrementalEncoder"
  ]
}

### encodings.utf_32.IncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalEncoder"
}

### encodings.utf_32.IncrementalEncoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalEncoder"
}

### encodings.utf_32.IncrementalEncoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalEncoder"
}

### encodings.utf_32.IncrementalEncoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalEncoder"
}

### encodings.utf_32.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "decode", 
    "reset"
  ], 
  "bases": [
    "codecs.StreamReader"
  ]
}

### encodings.utf_32.StreamReader.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.StreamReader"
}

### encodings.utf_32.StreamReader.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.StreamReader"
}

### encodings.utf_32.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "encode", 
    "reset"
  ], 
  "bases": [
    "codecs.StreamWriter"
  ]
}

### encodings.utf_32.StreamWriter.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.StreamWriter"
}

### encodings.utf_32.StreamWriter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.StreamWriter"
}

### encodings.utf_32.decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### encodings.utf_32.encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### encodings.utf_32.getregentry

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

- encodings.utf_32.IncrementalDecoder — DECLARES_METHOD → encodings.utf_32.IncrementalDecoder._buffer_decode (Runtime class dictionary)
- encodings.utf_32.IncrementalDecoder — DECLARES_METHOD → encodings.utf_32.IncrementalDecoder.getstate (Runtime class dictionary)
- encodings.utf_32.IncrementalDecoder — DECLARES_METHOD → encodings.utf_32.IncrementalDecoder.reset (Runtime class dictionary)
- encodings.utf_32.IncrementalDecoder — DECLARES_METHOD → encodings.utf_32.IncrementalDecoder.setstate (Runtime class dictionary)
- encodings.utf_32.IncrementalDecoder — INHERITS → codecs.BufferedIncrementalDecoder (Runtime class __bases__)
- encodings.utf_32.IncrementalEncoder — DECLARES_METHOD → encodings.utf_32.IncrementalEncoder.encode (Runtime class dictionary)
- encodings.utf_32.IncrementalEncoder — DECLARES_METHOD → encodings.utf_32.IncrementalEncoder.getstate (Runtime class dictionary)
- encodings.utf_32.IncrementalEncoder — DECLARES_METHOD → encodings.utf_32.IncrementalEncoder.reset (Runtime class dictionary)
- encodings.utf_32.IncrementalEncoder — DECLARES_METHOD → encodings.utf_32.IncrementalEncoder.setstate (Runtime class dictionary)
- encodings.utf_32.IncrementalEncoder — INHERITS → codecs.IncrementalEncoder (Runtime class __bases__)
- encodings.utf_32.StreamReader — DECLARES_METHOD → encodings.utf_32.StreamReader.decode (Runtime class dictionary)
- encodings.utf_32.StreamReader — DECLARES_METHOD → encodings.utf_32.StreamReader.reset (Runtime class dictionary)
- encodings.utf_32.StreamReader — INHERITS → codecs.StreamReader (Runtime class __bases__)
- encodings.utf_32.StreamWriter — DECLARES_METHOD → encodings.utf_32.StreamWriter.encode (Runtime class dictionary)
- encodings.utf_32.StreamWriter — DECLARES_METHOD → encodings.utf_32.StreamWriter.reset (Runtime class dictionary)
- encodings.utf_32.StreamWriter — INHERITS → codecs.StreamWriter (Runtime class __bases__)
- encodings.utf_32 — IMPORTS → codecs (Runtime module namespace reference)
- encodings.utf_32 — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:21Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
