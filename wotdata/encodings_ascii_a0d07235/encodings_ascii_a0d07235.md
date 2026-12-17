# encodings.ascii runtime API

- Module: encodings.ascii
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:27Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### encodings.ascii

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

### encodings.ascii.Codec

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

### encodings.ascii.Codec.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.ascii.Codec", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.ascii.Codec.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.ascii.Codec", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.ascii.IncrementalDecoder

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

### encodings.ascii.IncrementalDecoder.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.ascii.IncrementalDecoder", 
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
    "filename": "scripts/common/Lib/encodings/ascii.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.ascii.IncrementalEncoder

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

### encodings.ascii.IncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.ascii.IncrementalEncoder", 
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
    "filename": "scripts/common/Lib/encodings/ascii.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.ascii.StreamConverter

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
    "encodings.ascii.StreamWriter", 
    "encodings.ascii.StreamReader"
  ]
}

### encodings.ascii.StreamConverter.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.ascii.StreamConverter", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.ascii.StreamConverter.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "encodings.ascii.StreamConverter", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### encodings.ascii.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "encodings.ascii.Codec", 
    "codecs.StreamReader"
  ]
}

### encodings.ascii.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "encodings.ascii.Codec", 
    "codecs.StreamWriter"
  ]
}

### encodings.ascii.getregentry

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
    "filename": "scripts/common/Lib/encodings/ascii.py", 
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

- encodings.ascii.Codec — DECLARES_METHOD → encodings.ascii.Codec.decode (Runtime class dictionary)
- encodings.ascii.Codec — DECLARES_METHOD → encodings.ascii.Codec.encode (Runtime class dictionary)
- encodings.ascii.Codec — INHERITS → codecs.Codec (Runtime class __bases__)
- encodings.ascii.IncrementalDecoder — DECLARES_METHOD → encodings.ascii.IncrementalDecoder.decode (Runtime class dictionary)
- encodings.ascii.IncrementalDecoder — INHERITS → codecs.IncrementalDecoder (Runtime class __bases__)
- encodings.ascii.IncrementalEncoder — DECLARES_METHOD → encodings.ascii.IncrementalEncoder.encode (Runtime class dictionary)
- encodings.ascii.IncrementalEncoder — INHERITS → codecs.IncrementalEncoder (Runtime class __bases__)
- encodings.ascii.StreamConverter — DECLARES_METHOD → encodings.ascii.StreamConverter.decode (Runtime class dictionary)
- encodings.ascii.StreamConverter — DECLARES_METHOD → encodings.ascii.StreamConverter.encode (Runtime class dictionary)
- encodings.ascii.StreamConverter — INHERITS → encodings.ascii.StreamReader (Runtime class __bases__)
- encodings.ascii.StreamConverter — INHERITS → encodings.ascii.StreamWriter (Runtime class __bases__)
- encodings.ascii.StreamReader — INHERITS → codecs.StreamReader (Runtime class __bases__)
- encodings.ascii.StreamReader — INHERITS → encodings.ascii.Codec (Runtime class __bases__)
- encodings.ascii.StreamWriter — INHERITS → codecs.StreamWriter (Runtime class __bases__)
- encodings.ascii.StreamWriter — INHERITS → encodings.ascii.Codec (Runtime class __bases__)
- encodings.ascii — IMPORTS → codecs (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:27Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 16 relationships.
