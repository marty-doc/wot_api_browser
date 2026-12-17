# encodings.utf_8 runtime API

- Module: encodings.utf_8
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:28Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### encodings.utf_8

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 1, 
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
  "owner_class": "encodings.utf_8.IncrementalDecoder", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.utf_8.IncrementalEncoder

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

### encodings.utf_8.IncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_8.IncrementalEncoder", 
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
    "filename": "scripts/common/Lib/encodings/utf_8.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_8.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "encodings.utf_8.StreamReader", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.utf_8.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "encodings.utf_8.StreamWriter", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.utf_8.decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "input", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "strict"
    ], 
    "filename": "scripts/common/Lib/encodings/utf_8.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_8.encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.utf_8.getregentry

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
    "filename": "scripts/common/Lib/encodings/utf_8.py", 
    "first_line": 33, 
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

- 2026-12-17T12:00:28Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
