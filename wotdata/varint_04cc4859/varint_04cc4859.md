# varint runtime API

- Module: varint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:10Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### varint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "StringIO([s]) -- Return a StringIO-like stream for reading or writing", 
    "kind": "native_callable"
  }
}

### varint._read_one

- Kind: function
- Signature: (stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stream"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/varint.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### varint.decode_bytes

- Kind: function
- Signature: (buf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "buf"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/varint.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### varint.decode_stream

- Kind: function
- Signature: (stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stream"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/varint.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### varint.decode_zigzag

- Kind: function
- Signature: (n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "n"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/varint.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### varint.encode

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/varint.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### varint.encode_zigzag64

- Kind: function
- Signature: (n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "n"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/varint.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### varint.packByte

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/struct_helpers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### varint.unpackByte

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "char"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/struct_helpers.py", 
    "first_line": 6, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:10Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 0 relationships.
