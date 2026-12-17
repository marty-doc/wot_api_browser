# encodings.utf_32 runtime API

- Module: encodings.utf_32
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:28Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### encodings.utf_32

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 4, 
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
  "owner_class": "encodings.utf_32.IncrementalDecoder", 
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
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.IncrementalDecoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.IncrementalDecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.IncrementalDecoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.IncrementalEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "encodings.utf_32.IncrementalEncoder", 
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
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.IncrementalEncoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalEncoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.IncrementalEncoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalEncoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.IncrementalEncoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.IncrementalEncoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "encodings.utf_32.StreamReader", 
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
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.StreamReader.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.StreamReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "encodings.utf_32.StreamWriter", 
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
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.StreamWriter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.utf_32.StreamWriter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.decode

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
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.utf_32.encode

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

### encodings.utf_32.getregentry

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
    "filename": "scripts/common/Lib/encodings/utf_32.py", 
    "first_line": 141, 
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

- 2026-12-17T12:00:28Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
