# encodings.idna runtime API

- Module: encodings.idna
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:27Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### encodings.idna

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Codec", 
    "IncrementalDecoder", 
    "IncrementalEncoder", 
    "StreamReader", 
    "StreamWriter", 
    "ToASCII", 
    "ToUnicode", 
    "ace_prefix", 
    "codecs", 
    "dots", 
    "getregentry", 
    "nameprep", 
    "re", 
    "stringprep", 
    "uace_prefix", 
    "unicodedata"
  ]
}

### encodings.idna.Codec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "decode", 
    "encode"
  ], 
  "bases": [
    "codecs.Codec"
  ]
}

### encodings.idna.Codec.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.idna.Codec", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "input", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "strict"
    ], 
    "filename": "scripts/common/Lib/encodings/idna.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.idna.Codec.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.idna.Codec", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "input", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "strict"
    ], 
    "filename": "scripts/common/Lib/encodings/idna.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.idna.IncrementalDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buffer_decode"
  ], 
  "bases": [
    "codecs.BufferedIncrementalDecoder"
  ]
}

### encodings.idna.IncrementalDecoder._buffer_decode

- Kind: method
- Signature: (self, input, errors, final)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.idna.IncrementalDecoder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "input", 
      "errors", 
      "final"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/idna.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.idna.IncrementalEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buffer_encode"
  ], 
  "bases": [
    "codecs.BufferedIncrementalEncoder"
  ]
}

### encodings.idna.IncrementalEncoder._buffer_encode

- Kind: method
- Signature: (self, input, errors, final)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.idna.IncrementalEncoder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "input", 
      "errors", 
      "final"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/idna.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.idna.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "encodings.idna.Codec", 
    "codecs.StreamReader"
  ]
}

### encodings.idna.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "encodings.idna.Codec", 
    "codecs.StreamWriter"
  ]
}

### encodings.idna.ToASCII

- Kind: function
- Signature: (label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "label"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/idna.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.idna.ToUnicode

- Kind: function
- Signature: (label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "label"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/idna.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.idna.ace_prefix

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### encodings.idna.getregentry

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/idna.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.idna.nameprep

- Kind: function
- Signature: (label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "label"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/idna.py", 
    "first_line": 14, 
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

- encodings.idna.Codec — DECLARES_METHOD → encodings.idna.Codec.decode (Runtime class dictionary)
- encodings.idna.Codec — DECLARES_METHOD → encodings.idna.Codec.encode (Runtime class dictionary)
- encodings.idna.Codec — INHERITS → codecs.Codec (Runtime class __bases__)
- encodings.idna.IncrementalDecoder — DECLARES_METHOD → encodings.idna.IncrementalDecoder._buffer_decode (Runtime class dictionary)
- encodings.idna.IncrementalDecoder — INHERITS → codecs.BufferedIncrementalDecoder (Runtime class __bases__)
- encodings.idna.IncrementalEncoder — DECLARES_METHOD → encodings.idna.IncrementalEncoder._buffer_encode (Runtime class dictionary)
- encodings.idna.IncrementalEncoder — INHERITS → codecs.BufferedIncrementalEncoder (Runtime class __bases__)
- encodings.idna.StreamReader — INHERITS → codecs.StreamReader (Runtime class __bases__)
- encodings.idna.StreamReader — INHERITS → encodings.idna.Codec (Runtime class __bases__)
- encodings.idna.StreamWriter — INHERITS → codecs.StreamWriter (Runtime class __bases__)
- encodings.idna.StreamWriter — INHERITS → encodings.idna.Codec (Runtime class __bases__)
- encodings.idna — IMPORTS → codecs (Runtime module namespace reference)
- encodings.idna — IMPORTS → re (Runtime module namespace reference)
- encodings.idna — IMPORTS → stringprep (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:27Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
