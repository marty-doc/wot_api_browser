# json runtime API

- Module: json
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:22Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### json

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "JSONDecoder", 
    "JSONEncoder", 
    "_default_decoder", 
    "_default_encoder", 
    "decoder", 
    "dump", 
    "dumps", 
    "encoder", 
    "load", 
    "loads", 
    "scanner"
  ]
}

### json.JSONDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "decode", 
    "raw_decode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.JSONDecoder.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.JSONDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "s", 
      "_w"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.JSONDecoder.raw_decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.JSONDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "s", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.JSONEncoder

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

### json.JSONEncoder.default

- Kind: method
- Signature: (self, o)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.JSONEncoder", 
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

### json.JSONEncoder.encode

- Kind: method
- Signature: (self, o)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.JSONEncoder", 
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

### json.JSONEncoder.iterencode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.JSONEncoder", 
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

### json._default_decoder

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "strict", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "parse_constant", 
      "type": "__builtin__.builtin_function_or_method"
    }, 
    {
      "name": "parse_array", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "parse_float", 
      "type": "__builtin__.type"
    }, 
    {
      "name": "object_hook", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "encoding", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "scan_once", 
      "type": "_json.Scanner"
    }, 
    {
      "name": "object_pairs_hook", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parse_object", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "parse_int", 
      "type": "__builtin__.type"
    }, 
    {
      "name": "parse_string", 
      "type": "__builtin__.builtin_function_or_method"
    }
  ], 
  "class": "json.decoder.JSONDecoder"
}

### json._default_encoder

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "indent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "skipkeys", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "encoding", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "allow_nan", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "ensure_ascii", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "sort_keys", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "check_circular", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "json.encoder.JSONEncoder"
}

### json.dump

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "obj", 
      "fp", 
      "skipkeys", 
      "ensure_ascii", 
      "check_circular", 
      "allow_nan", 
      "cls", 
      "indent", 
      "separators", 
      "encoding", 
      "default", 
      "sort_keys"
    ], 
    "code_flags": 75, 
    "defaults": [
      "False", 
      "True", 
      "True", 
      "True", 
      "", 
      "", 
      "", 
      "utf-8", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/Lib/json/__init__.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### json.dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "obj", 
      "skipkeys", 
      "ensure_ascii", 
      "check_circular", 
      "allow_nan", 
      "cls", 
      "indent", 
      "separators", 
      "encoding", 
      "default", 
      "sort_keys"
    ], 
    "code_flags": 75, 
    "defaults": [
      "False", 
      "True", 
      "True", 
      "True", 
      "", 
      "", 
      "", 
      "utf-8", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/Lib/json/__init__.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### json.load

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "fp", 
      "encoding", 
      "cls", 
      "object_hook", 
      "parse_float", 
      "parse_int", 
      "parse_constant", 
      "object_pairs_hook"
    ], 
    "code_flags": 75, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/json/__init__.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### json.loads

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "s", 
      "encoding", 
      "cls", 
      "object_hook", 
      "parse_float", 
      "parse_int", 
      "parse_constant", 
      "object_pairs_hook"
    ], 
    "code_flags": 75, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/json/__init__.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- json.JSONDecoder — DECLARES_METHOD → json.JSONDecoder.decode (Runtime class dictionary)
- json.JSONDecoder — DECLARES_METHOD → json.JSONDecoder.raw_decode (Runtime class dictionary)
- json.JSONDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- json.JSONEncoder — DECLARES_METHOD → json.JSONEncoder.default (Runtime class dictionary)
- json.JSONEncoder — DECLARES_METHOD → json.JSONEncoder.encode (Runtime class dictionary)
- json.JSONEncoder — DECLARES_METHOD → json.JSONEncoder.iterencode (Runtime class dictionary)
- json.JSONEncoder — INHERITS → __builtin__.object (Runtime class __bases__)
- json — EXPOSES_RUNTIME_INSTANCE → json.decoder.JSONDecoder (Instance found in module global namespace)
- json — EXPOSES_RUNTIME_INSTANCE → json.encoder.JSONEncoder (Instance found in module global namespace)
- json — IMPORTS → json.decoder (Runtime module namespace reference)
- json — IMPORTS → json.encoder (Runtime module namespace reference)
- json — IMPORTS → json.scanner (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:22Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 12 relationships.
