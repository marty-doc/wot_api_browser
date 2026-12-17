# json.decoder runtime API

- Module: json.decoder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:52Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### json.decoder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BACKSLASH", 
    "DEFAULT_ENCODING", 
    "FLAGS", 
    "JSONArray", 
    "JSONDecoder", 
    "JSONObject", 
    "NaN", 
    "NegInf", 
    "PosInf", 
    "STRINGCHUNK", 
    "WHITESPACE", 
    "WHITESPACE_STR", 
    "_CONSTANTS", 
    "_decode_uXXXX", 
    "_floatconstants", 
    "c_scanstring", 
    "errmsg", 
    "linecol", 
    "py_scanstring", 
    "re", 
    "scanner", 
    "scanstring", 
    "struct", 
    "sys"
  ]
}

### json.decoder.DEFAULT_ENCODING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### json.decoder.FLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### json.decoder.JSONArray

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "s_and_end", 
      "scan_once", 
      "_w", 
      "_ws"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      " \t\n\r"
    ], 
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.decoder.JSONDecoder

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

### json.decoder.JSONDecoder.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.decoder.JSONDecoder", 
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

### json.decoder.JSONDecoder.raw_decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "json.decoder.JSONDecoder", 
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

### json.decoder.JSONObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "s_and_end", 
      "encoding", 
      "strict", 
      "scan_once", 
      "object_hook", 
      "object_pairs_hook", 
      "_w", 
      "_ws"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      " \t\n\r"
    ], 
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.decoder.NaN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### json.decoder.NegInf

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### json.decoder.PosInf

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### json.decoder.WHITESPACE_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### json.decoder._decode_uXXXX

- Kind: function
- Signature: (s, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "pos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.decoder._floatconstants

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
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.decoder.c_scanstring

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

scanstring(basestring, end, encoding, strict=True) -> (str, end)

Scan the string s for a JSON string. End is the index of the
character in s after the quote that started the JSON string.
Unescapes all valid JSON string escape sequences and raises ValueError
on attempt to decode an invalid string. If strict is False then literal
control characters are allowed in the string.

Returns a tuple of the decoded string and the index of the character in s
after the end quote.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "scanstring(basestring, end, encoding, strict=True) -> (str, end)\n\nScan the string s for a JSON string. End is the index of the\ncharacter in s after the quote that started the JSON string.\nUnescapes all valid JSON string escape sequences and raises ValueError\non attempt to decode an invalid string. If strict is False then literal\ncontrol characters are allowed in the string.\n\nReturns a tuple of the decoded string and the index of the character in s\nafter the end quote.", 
    "kind": "native_callable"
  }
}

### json.decoder.errmsg

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "msg", 
      "doc", 
      "pos", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.decoder.linecol

- Kind: function
- Signature: (doc, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "doc", 
      "pos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.decoder.py_scanstring

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "s", 
      "end", 
      "encoding", 
      "strict", 
      "_b", 
      "_m"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True", 
      "<default:__builtin__.dict>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/json/decoder.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### json.decoder.scanstring

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

scanstring(basestring, end, encoding, strict=True) -> (str, end)

Scan the string s for a JSON string. End is the index of the
character in s after the quote that started the JSON string.
Unescapes all valid JSON string escape sequences and raises ValueError
on attempt to decode an invalid string. If strict is False then literal
control characters are allowed in the string.

Returns a tuple of the decoded string and the index of the character in s
after the end quote.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "scanstring(basestring, end, encoding, strict=True) -> (str, end)\n\nScan the string s for a JSON string. End is the index of the\ncharacter in s after the quote that started the JSON string.\nUnescapes all valid JSON string escape sequences and raises ValueError\non attempt to decode an invalid string. If strict is False then literal\ncontrol characters are allowed in the string.\n\nReturns a tuple of the decoded string and the index of the character in s\nafter the end quote.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- json.decoder.JSONDecoder — DECLARES_METHOD → json.decoder.JSONDecoder.decode (Runtime class dictionary)
- json.decoder.JSONDecoder — DECLARES_METHOD → json.decoder.JSONDecoder.raw_decode (Runtime class dictionary)
- json.decoder.JSONDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- json.decoder — IMPORTS → json.scanner (Runtime module namespace reference)
- json.decoder — IMPORTS → re (Runtime module namespace reference)
- json.decoder — IMPORTS → struct (Runtime module namespace reference)
- json.decoder — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:52Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 7 relationships.
