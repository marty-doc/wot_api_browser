# json.encoder runtime API

- Module: json.encoder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:53Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### json.encoder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ESCAPE", 
    "ESCAPE_ASCII", 
    "ESCAPE_DCT", 
    "FLOAT_REPR", 
    "HAS_UTF8", 
    "INFINITY", 
    "JSONEncoder", 
    "_make_iterencode", 
    "c_encode_basestring_ascii", 
    "c_make_encoder", 
    "encode_basestring", 
    "encode_basestring_ascii", 
    "i", 
    "py_encode_basestring_ascii", 
    "re"
  ]
}

### json.encoder.INFINITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### json.encoder.JSONEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "encode", 
    "item_separator", 
    "iterencode", 
    "key_separator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.encoder.JSONEncoder.default

- Kind: method
- Signature: (self, o)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.encoder.JSONEncoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "o"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/json/encoder.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.encoder.JSONEncoder.encode

- Kind: method
- Signature: (self, o)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.encoder.JSONEncoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "o"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/json/encoder.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.encoder.JSONEncoder.iterencode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.encoder.JSONEncoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "o", 
      "_one_shot"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/Lib/json/encoder.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.encoder._make_iterencode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 21, 
    "argument_names": [
      "markers", 
      "_default", 
      "_encoder", 
      "_indent", 
      "_floatstr", 
      "_key_separator", 
      "_item_separator", 
      "_sort_keys", 
      "_skipkeys", 
      "_one_shot", 
      "ValueError", 
      "basestring", 
      "dict", 
      "float", 
      "id", 
      "int", 
      "isinstance", 
      "list", 
      "long", 
      "str", 
      "tuple"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/Lib/json/encoder.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.encoder.c_encode_basestring_ascii

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

encode_basestring_ascii(basestring) -> str

Return an ASCII-only JSON representation of a Python string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "encode_basestring_ascii(basestring) -> str\n\nReturn an ASCII-only JSON representation of a Python string", 
    "kind": "native_callable"
  }
}

### json.encoder.c_make_encoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_iterencode(obj, _current_indent_level) -> iterable

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "default", 
    "encoder", 
    "indent", 
    "item_separator", 
    "key_separator", 
    "markers", 
    "skipkeys", 
    "sort_keys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.encoder.encode_basestring

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/json/encoder.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.encoder.encode_basestring_ascii

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

encode_basestring_ascii(basestring) -> str

Return an ASCII-only JSON representation of a Python string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "encode_basestring_ascii(basestring) -> str\n\nReturn an ASCII-only JSON representation of a Python string", 
    "kind": "native_callable"
  }
}

### json.encoder.i

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### json.encoder.py_encode_basestring_ascii

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/json/encoder.py", 
    "first_line": 42, 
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

- json.encoder.JSONEncoder — DECLARES_METHOD → json.encoder.JSONEncoder.default (Runtime class dictionary)
- json.encoder.JSONEncoder — DECLARES_METHOD → json.encoder.JSONEncoder.encode (Runtime class dictionary)
- json.encoder.JSONEncoder — DECLARES_METHOD → json.encoder.JSONEncoder.iterencode (Runtime class dictionary)
- json.encoder.JSONEncoder — INHERITS → __builtin__.object (Runtime class __bases__)
- json.encoder.c_make_encoder — INHERITS → __builtin__.object (Runtime class __bases__)
- json.encoder — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:53Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 6 relationships.
