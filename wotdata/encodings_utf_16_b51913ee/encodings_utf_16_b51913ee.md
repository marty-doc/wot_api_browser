# encodings.utf_16 runtime API

- Module: encodings.utf_16
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:21Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### encodings.utf_16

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

### encodings.utf_16.IncrementalDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_buffer_decode", 
    "reset"
  ], 
  "bases": [
    "codecs.BufferedIncrementalDecoder"
  ]
}

### encodings.utf_16.IncrementalDecoder._buffer_decode

- Kind: method
- Signature: (self, input, errors, final)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.IncrementalDecoder"
}

### encodings.utf_16.IncrementalDecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.IncrementalDecoder"
}

### encodings.utf_16.IncrementalEncoder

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

### encodings.utf_16.IncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.IncrementalEncoder"
}

### encodings.utf_16.IncrementalEncoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.IncrementalEncoder"
}

### encodings.utf_16.IncrementalEncoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.IncrementalEncoder"
}

### encodings.utf_16.IncrementalEncoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.IncrementalEncoder"
}

### encodings.utf_16.StreamReader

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

### encodings.utf_16.StreamReader.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.StreamReader"
}

### encodings.utf_16.StreamReader.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.StreamReader"
}

### encodings.utf_16.StreamWriter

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

### encodings.utf_16.StreamWriter.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.StreamWriter"
}

### encodings.utf_16.StreamWriter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_16.StreamWriter"
}

### encodings.utf_16.decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### encodings.utf_16.encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### encodings.utf_16.getregentry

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

- encodings.utf_16.IncrementalDecoder — DECLARES_METHOD → encodings.utf_16.IncrementalDecoder._buffer_decode (Runtime class dictionary)
- encodings.utf_16.IncrementalDecoder — DECLARES_METHOD → encodings.utf_16.IncrementalDecoder.reset (Runtime class dictionary)
- encodings.utf_16.IncrementalDecoder — INHERITS → codecs.BufferedIncrementalDecoder (Runtime class __bases__)
- encodings.utf_16.IncrementalEncoder — DECLARES_METHOD → encodings.utf_16.IncrementalEncoder.encode (Runtime class dictionary)
- encodings.utf_16.IncrementalEncoder — DECLARES_METHOD → encodings.utf_16.IncrementalEncoder.getstate (Runtime class dictionary)
- encodings.utf_16.IncrementalEncoder — DECLARES_METHOD → encodings.utf_16.IncrementalEncoder.reset (Runtime class dictionary)
- encodings.utf_16.IncrementalEncoder — DECLARES_METHOD → encodings.utf_16.IncrementalEncoder.setstate (Runtime class dictionary)
- encodings.utf_16.IncrementalEncoder — INHERITS → codecs.IncrementalEncoder (Runtime class __bases__)
- encodings.utf_16.StreamReader — DECLARES_METHOD → encodings.utf_16.StreamReader.decode (Runtime class dictionary)
- encodings.utf_16.StreamReader — DECLARES_METHOD → encodings.utf_16.StreamReader.reset (Runtime class dictionary)
- encodings.utf_16.StreamReader — INHERITS → codecs.StreamReader (Runtime class __bases__)
- encodings.utf_16.StreamWriter — DECLARES_METHOD → encodings.utf_16.StreamWriter.encode (Runtime class dictionary)
- encodings.utf_16.StreamWriter — DECLARES_METHOD → encodings.utf_16.StreamWriter.reset (Runtime class dictionary)
- encodings.utf_16.StreamWriter — INHERITS → codecs.StreamWriter (Runtime class __bases__)
- encodings.utf_16 — IMPORTS → codecs (Runtime module namespace reference)
- encodings.utf_16 — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:21Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 16 relationships.
