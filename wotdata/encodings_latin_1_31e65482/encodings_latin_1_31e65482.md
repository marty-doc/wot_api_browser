# encodings.latin_1 runtime API

- Module: encodings.latin_1
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:27Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### encodings.latin_1

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Codec", 
    "IncrementalDecoder", 
    "IncrementalEncoder", 
    "StreamConverter", 
    "StreamReader", 
    "StreamWriter", 
    "codecs", 
    "getregentry"
  ]
}

### encodings.latin_1.Codec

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

### encodings.latin_1.Codec.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.latin_1.Codec", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.latin_1.Codec.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.latin_1.Codec", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.latin_1.IncrementalDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "decode"
  ], 
  "bases": [
    "codecs.IncrementalDecoder"
  ]
}

### encodings.latin_1.IncrementalDecoder.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.latin_1.IncrementalDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "input", 
      "final"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/Lib/encodings/latin_1.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.latin_1.IncrementalEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "encode"
  ], 
  "bases": [
    "codecs.IncrementalEncoder"
  ]
}

### encodings.latin_1.IncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.latin_1.IncrementalEncoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "input", 
      "final"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/Lib/encodings/latin_1.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.latin_1.StreamConverter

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
    "encodings.latin_1.StreamWriter", 
    "encodings.latin_1.StreamReader"
  ]
}

### encodings.latin_1.StreamConverter.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.latin_1.StreamConverter", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.latin_1.StreamConverter.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.latin_1.StreamConverter", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.latin_1.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "encodings.latin_1.Codec", 
    "codecs.StreamReader"
  ]
}

### encodings.latin_1.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "encodings.latin_1.Codec", 
    "codecs.StreamWriter"
  ]
}

### encodings.latin_1.getregentry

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
    "filename": "scripts/common/Lib/encodings/latin_1.py", 
    "first_line": 41, 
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

- encodings.latin_1.Codec — DECLARES_METHOD → encodings.latin_1.Codec.decode (Runtime class dictionary)
- encodings.latin_1.Codec — DECLARES_METHOD → encodings.latin_1.Codec.encode (Runtime class dictionary)
- encodings.latin_1.Codec — INHERITS → codecs.Codec (Runtime class __bases__)
- encodings.latin_1.IncrementalDecoder — DECLARES_METHOD → encodings.latin_1.IncrementalDecoder.decode (Runtime class dictionary)
- encodings.latin_1.IncrementalDecoder — INHERITS → codecs.IncrementalDecoder (Runtime class __bases__)
- encodings.latin_1.IncrementalEncoder — DECLARES_METHOD → encodings.latin_1.IncrementalEncoder.encode (Runtime class dictionary)
- encodings.latin_1.IncrementalEncoder — INHERITS → codecs.IncrementalEncoder (Runtime class __bases__)
- encodings.latin_1.StreamConverter — DECLARES_METHOD → encodings.latin_1.StreamConverter.decode (Runtime class dictionary)
- encodings.latin_1.StreamConverter — DECLARES_METHOD → encodings.latin_1.StreamConverter.encode (Runtime class dictionary)
- encodings.latin_1.StreamConverter — INHERITS → encodings.latin_1.StreamReader (Runtime class __bases__)
- encodings.latin_1.StreamConverter — INHERITS → encodings.latin_1.StreamWriter (Runtime class __bases__)
- encodings.latin_1.StreamReader — INHERITS → codecs.StreamReader (Runtime class __bases__)
- encodings.latin_1.StreamReader — INHERITS → encodings.latin_1.Codec (Runtime class __bases__)
- encodings.latin_1.StreamWriter — INHERITS → codecs.StreamWriter (Runtime class __bases__)
- encodings.latin_1.StreamWriter — INHERITS → encodings.latin_1.Codec (Runtime class __bases__)
- encodings.latin_1 — IMPORTS → codecs (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:27Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 16 relationships.
