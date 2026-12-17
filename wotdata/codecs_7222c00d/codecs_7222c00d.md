# codecs runtime API

- Module: codecs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:59Z
- Symbols: 132
- Resources: 0

## Runtime symbols

### codecs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "BOM", 
    "BOM32_BE", 
    "BOM32_LE", 
    "BOM64_BE", 
    "BOM64_LE", 
    "BOM_BE", 
    "BOM_LE", 
    "BOM_UTF16", 
    "BOM_UTF16_BE", 
    "BOM_UTF16_LE", 
    "BOM_UTF32", 
    "BOM_UTF32_BE", 
    "BOM_UTF32_LE", 
    "BOM_UTF8", 
    "BufferedIncrementalDecoder", 
    "BufferedIncrementalEncoder", 
    "Codec", 
    "CodecInfo", 
    "EncodedFile", 
    "IncrementalDecoder", 
    "IncrementalEncoder", 
    "StreamReader", 
    "StreamReaderWriter", 
    "StreamRecoder", 
    "StreamWriter", 
    "_false", 
    "ascii_decode", 
    "ascii_encode", 
    "backslashreplace_errors", 
    "charbuffer_encode", 
    "charmap_build", 
    "charmap_decode", 
    "charmap_encode", 
    "decode", 
    "encode", 
    "escape_decode", 
    "escape_encode", 
    "getdecoder", 
    "getencoder", 
    "getincrementaldecoder", 
    "getincrementalencoder", 
    "getreader", 
    "getwriter", 
    "ignore_errors", 
    "iterdecode", 
    "iterencode", 
    "latin_1_decode", 
    "latin_1_encode", 
    "lookup", 
    "lookup_error", 
    "make_encoding_map", 
    "make_identity_dict", 
    "mbcs_decode", 
    "mbcs_encode", 
    "open", 
    "raw_unicode_escape_decode", 
    "raw_unicode_escape_encode", 
    "readbuffer_encode", 
    "register", 
    "register_error", 
    "replace_errors", 
    "strict_errors", 
    "sys", 
    "unicode_escape_decode", 
    "unicode_escape_encode", 
    "unicode_internal_decode", 
    "unicode_internal_encode", 
    "utf_16_be_decode", 
    "utf_16_be_encode", 
    "utf_16_decode", 
    "utf_16_encode", 
    "utf_16_ex_decode", 
    "utf_16_le_decode", 
    "utf_16_le_encode", 
    "utf_32_be_decode", 
    "utf_32_be_encode", 
    "utf_32_decode", 
    "utf_32_encode", 
    "utf_32_ex_decode", 
    "utf_32_le_decode", 
    "utf_32_le_encode", 
    "utf_7_decode", 
    "utf_7_encode", 
    "utf_8_decode", 
    "utf_8_encode", 
    "xmlcharrefreplace_errors"
  ]
}

### codecs.BOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM32_BE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM32_LE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM64_BE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM64_LE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_BE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_LE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_UTF16

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_UTF16_BE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_UTF16_LE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_UTF32

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_UTF32_BE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_UTF32_LE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BOM_UTF8

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### codecs.BufferedIncrementalDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_buffer_decode", 
    "decode", 
    "getstate", 
    "reset", 
    "setstate"
  ], 
  "bases": [
    "codecs.IncrementalDecoder"
  ]
}

### codecs.BufferedIncrementalDecoder._buffer_decode

- Kind: method
- Signature: (self, input, errors, final)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalDecoder.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalDecoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalDecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalDecoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_buffer_encode", 
    "encode", 
    "getstate", 
    "reset", 
    "setstate"
  ], 
  "bases": [
    "codecs.IncrementalEncoder"
  ]
}

### codecs.BufferedIncrementalEncoder._buffer_encode

- Kind: method
- Signature: (self, input, errors, final)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalEncoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalEncoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.BufferedIncrementalEncoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.Codec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "decode", 
    "encode"
  ], 
  "bases": []
}

### codecs.Codec.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.Codec", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.Codec.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.Codec", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.CodecInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_is_text_encoding"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### codecs.EncodedFile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "file", 
      "data_encoding", 
      "file_encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "strict"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.IncrementalDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "decode", 
    "getstate", 
    "reset", 
    "setstate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### codecs.IncrementalDecoder.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalDecoder", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.IncrementalDecoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.IncrementalDecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.IncrementalDecoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.IncrementalEncoder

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
    "__builtin__.object"
  ]
}

### codecs.IncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalEncoder", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.IncrementalEncoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalEncoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.IncrementalEncoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalEncoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.IncrementalEncoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalEncoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "decode", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "reset", 
    "seek"
  ], 
  "bases": [
    "codecs.Codec"
  ]
}

### codecs.StreamReader.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader", 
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
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReader.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReader.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "size", 
      "chars", 
      "firstline"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1", 
      "-1", 
      "False"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReader.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "size", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReader.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sizehint", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReader.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReader.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offset", 
      "whence"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReaderWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "encoding", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "reset", 
    "seek", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### codecs.StreamReaderWriter.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReaderWriter.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReaderWriter.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReaderWriter.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizehint"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReaderWriter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReaderWriter.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offset", 
      "whence"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReaderWriter.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamReaderWriter.writelines

- Kind: method
- Signature: (self, list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "list"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamRecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "data_encoding", 
    "file_encoding", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "reset", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### codecs.StreamRecoder.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamRecoder.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamRecoder.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamRecoder.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizehint"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamRecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamRecoder.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamRecoder.writelines

- Kind: method
- Signature: (self, list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "list"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "reset", 
    "seek", 
    "write", 
    "writelines"
  ], 
  "bases": [
    "codecs.Codec"
  ]
}

### codecs.StreamWriter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamWriter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamWriter.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamWriter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offset", 
      "whence"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamWriter.write

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamWriter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.StreamWriter.writelines

- Kind: method
- Signature: (self, list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamWriter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "list"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs._false

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### codecs.ascii_decode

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

### codecs.ascii_encode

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

### codecs.backslashreplace_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'backslashreplace' error handling, which replaces an unencodable character with a backslashed escape sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Implements the 'backslashreplace' error handling, which replaces an unencodable character with a backslashed escape sequence.", 
    "kind": "native_callable"
  }
}

### codecs.charbuffer_encode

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

### codecs.charmap_build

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

### codecs.charmap_decode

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

### codecs.charmap_encode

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

### codecs.decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

decode(obj, [encoding[,errors]]) -> object

Decodes obj using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a ValueError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle ValueErrors.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "decode(obj, [encoding[,errors]]) -> object\n\nDecodes obj using the codec registered for encoding. encoding defaults\nto the default encoding. errors may be given to set a different error\nhandling scheme. Default is 'strict' meaning that encoding errors raise\na ValueError. Other possible values are 'ignore' and 'replace'\nas well as any other name registered with codecs.register_error that is\nable to handle ValueErrors.", 
    "kind": "native_callable"
  }
}

### codecs.encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

encode(obj, [encoding[,errors]]) -> object

Encodes obj using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a ValueError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle ValueErrors.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "encode(obj, [encoding[,errors]]) -> object\n\nEncodes obj using the codec registered for encoding. encoding defaults\nto the default encoding. errors may be given to set a different error\nhandling scheme. Default is 'strict' meaning that encoding errors raise\na ValueError. Other possible values are 'ignore', 'replace' and\n'xmlcharrefreplace' as well as any other name registered with\ncodecs.register_error that can handle ValueErrors.", 
    "kind": "native_callable"
  }
}

### codecs.escape_decode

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

### codecs.escape_encode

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

### codecs.getdecoder

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.getencoder

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.getincrementaldecoder

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.getincrementalencoder

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.getreader

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.getwriter

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.ignore_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'ignore' error handling, which ignores malformed data and continues.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Implements the 'ignore' error handling, which ignores malformed data and continues.", 
    "kind": "native_callable"
  }
}

### codecs.iterdecode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "iterator", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 107, 
    "defaults": [
      "strict"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### codecs.iterencode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "iterator", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 107, 
    "defaults": [
      "strict"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### codecs.latin_1_decode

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

### codecs.latin_1_encode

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

### codecs.lookup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lookup(encoding) -> CodecInfo

Looks up a codec tuple in the Python codec registry and returns
a CodecInfo object.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "lookup(encoding) -> CodecInfo\n\nLooks up a codec tuple in the Python codec registry and returns\na CodecInfo object.", 
    "kind": "native_callable"
  }
}

### codecs.lookup_error

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lookup_error(errors) -> handler

Return the error handler for the specified error handling name
or raise a LookupError, if no handler exists under this name.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "lookup_error(errors) -> handler\n\nReturn the error handler for the specified error handling name\nor raise a LookupError, if no handler exists under this name.", 
    "kind": "native_callable"
  }
}

### codecs.make_encoding_map

- Kind: function
- Signature: (decoding_map)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "decoding_map"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 1064, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.make_identity_dict

- Kind: function
- Signature: (rng)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rng"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.mbcs_decode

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

### codecs.mbcs_encode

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

### codecs.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "filename", 
      "mode", 
      "encoding", 
      "errors", 
      "buffering"
    ], 
    "code_flags": 67, 
    "defaults": [
      "rb", 
      "", 
      "strict", 
      "1"
    ], 
    "filename": "scripts/common/Lib/codecs.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codecs.raw_unicode_escape_decode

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

### codecs.raw_unicode_escape_encode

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

### codecs.readbuffer_encode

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

### codecs.register

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

register(search_function)

Register a codec search function. Search functions are expected to take
one argument, the encoding name in all lower case letters, and return
a tuple of functions (encoder, decoder, stream_reader, stream_writer)
(or a CodecInfo object).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "register(search_function)\n\nRegister a codec search function. Search functions are expected to take\none argument, the encoding name in all lower case letters, and return\na tuple of functions (encoder, decoder, stream_reader, stream_writer)\n(or a CodecInfo object).", 
    "kind": "native_callable"
  }
}

### codecs.register_error

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

register_error(errors, handler)

Register the specified error handler under the name
errors. handler must be a callable object, that
will be called with an exception instance containing
information about the location of the encoding/decoding
error and must return a (replacement, new position) tuple.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "register_error(errors, handler)\n\nRegister the specified error handler under the name\nerrors. handler must be a callable object, that\nwill be called with an exception instance containing\ninformation about the location of the encoding/decoding\nerror and must return a (replacement, new position) tuple.", 
    "kind": "native_callable"
  }
}

### codecs.replace_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'replace' error handling, which replaces malformed data with a replacement marker.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Implements the 'replace' error handling, which replaces malformed data with a replacement marker.", 
    "kind": "native_callable"
  }
}

### codecs.strict_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'strict' error handling, which raises a UnicodeError on coding errors.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Implements the 'strict' error handling, which raises a UnicodeError on coding errors.", 
    "kind": "native_callable"
  }
}

### codecs.unicode_escape_decode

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

### codecs.unicode_escape_encode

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

### codecs.unicode_internal_decode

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

### codecs.unicode_internal_encode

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

### codecs.utf_16_be_decode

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

### codecs.utf_16_be_encode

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

### codecs.utf_16_decode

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

### codecs.utf_16_encode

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

### codecs.utf_16_ex_decode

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

### codecs.utf_16_le_decode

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

### codecs.utf_16_le_encode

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

### codecs.utf_32_be_decode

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

### codecs.utf_32_be_encode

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

### codecs.utf_32_decode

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

### codecs.utf_32_encode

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

### codecs.utf_32_ex_decode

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

### codecs.utf_32_le_decode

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

### codecs.utf_32_le_encode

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

### codecs.utf_7_decode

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

### codecs.utf_7_encode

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

### codecs.utf_8_decode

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

### codecs.utf_8_encode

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

### codecs.xmlcharrefreplace_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'xmlcharrefreplace' error handling, which replaces an unencodable character with the appropriate XML character reference.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Implements the 'xmlcharrefreplace' error handling, which replaces an unencodable character with the appropriate XML character reference.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- codecs.BufferedIncrementalDecoder — DECLARES_METHOD → codecs.BufferedIncrementalDecoder._buffer_decode (Runtime class dictionary)
- codecs.BufferedIncrementalDecoder — DECLARES_METHOD → codecs.BufferedIncrementalDecoder.decode (Runtime class dictionary)
- codecs.BufferedIncrementalDecoder — DECLARES_METHOD → codecs.BufferedIncrementalDecoder.getstate (Runtime class dictionary)
- codecs.BufferedIncrementalDecoder — DECLARES_METHOD → codecs.BufferedIncrementalDecoder.reset (Runtime class dictionary)
- codecs.BufferedIncrementalDecoder — DECLARES_METHOD → codecs.BufferedIncrementalDecoder.setstate (Runtime class dictionary)
- codecs.BufferedIncrementalDecoder — INHERITS → codecs.IncrementalDecoder (Runtime class __bases__)
- codecs.BufferedIncrementalEncoder — DECLARES_METHOD → codecs.BufferedIncrementalEncoder._buffer_encode (Runtime class dictionary)
- codecs.BufferedIncrementalEncoder — DECLARES_METHOD → codecs.BufferedIncrementalEncoder.encode (Runtime class dictionary)
- codecs.BufferedIncrementalEncoder — DECLARES_METHOD → codecs.BufferedIncrementalEncoder.getstate (Runtime class dictionary)
- codecs.BufferedIncrementalEncoder — DECLARES_METHOD → codecs.BufferedIncrementalEncoder.reset (Runtime class dictionary)
- codecs.BufferedIncrementalEncoder — DECLARES_METHOD → codecs.BufferedIncrementalEncoder.setstate (Runtime class dictionary)
- codecs.BufferedIncrementalEncoder — INHERITS → codecs.IncrementalEncoder (Runtime class __bases__)
- codecs.CodecInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- codecs.Codec — DECLARES_METHOD → codecs.Codec.decode (Runtime class dictionary)
- codecs.Codec — DECLARES_METHOD → codecs.Codec.encode (Runtime class dictionary)
- codecs.IncrementalDecoder — DECLARES_METHOD → codecs.IncrementalDecoder.decode (Runtime class dictionary)
- codecs.IncrementalDecoder — DECLARES_METHOD → codecs.IncrementalDecoder.getstate (Runtime class dictionary)
- codecs.IncrementalDecoder — DECLARES_METHOD → codecs.IncrementalDecoder.reset (Runtime class dictionary)
- codecs.IncrementalDecoder — DECLARES_METHOD → codecs.IncrementalDecoder.setstate (Runtime class dictionary)
- codecs.IncrementalDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- codecs.IncrementalEncoder — DECLARES_METHOD → codecs.IncrementalEncoder.encode (Runtime class dictionary)
- codecs.IncrementalEncoder — DECLARES_METHOD → codecs.IncrementalEncoder.getstate (Runtime class dictionary)
- codecs.IncrementalEncoder — DECLARES_METHOD → codecs.IncrementalEncoder.reset (Runtime class dictionary)
- codecs.IncrementalEncoder — DECLARES_METHOD → codecs.IncrementalEncoder.setstate (Runtime class dictionary)
- codecs.IncrementalEncoder — INHERITS → __builtin__.object (Runtime class __bases__)
- codecs.StreamReaderWriter — DECLARES_METHOD → codecs.StreamReaderWriter.next (Runtime class dictionary)
- codecs.StreamReaderWriter — DECLARES_METHOD → codecs.StreamReaderWriter.read (Runtime class dictionary)
- codecs.StreamReaderWriter — DECLARES_METHOD → codecs.StreamReaderWriter.readline (Runtime class dictionary)
- codecs.StreamReaderWriter — DECLARES_METHOD → codecs.StreamReaderWriter.readlines (Runtime class dictionary)
- codecs.StreamReaderWriter — DECLARES_METHOD → codecs.StreamReaderWriter.reset (Runtime class dictionary)
- codecs.StreamReaderWriter — DECLARES_METHOD → codecs.StreamReaderWriter.seek (Runtime class dictionary)
- codecs.StreamReaderWriter — DECLARES_METHOD → codecs.StreamReaderWriter.write (Runtime class dictionary)
- codecs.StreamReaderWriter — DECLARES_METHOD → codecs.StreamReaderWriter.writelines (Runtime class dictionary)
- codecs.StreamReader — DECLARES_METHOD → codecs.StreamReader.decode (Runtime class dictionary)
- codecs.StreamReader — DECLARES_METHOD → codecs.StreamReader.next (Runtime class dictionary)
- codecs.StreamReader — DECLARES_METHOD → codecs.StreamReader.read (Runtime class dictionary)
- codecs.StreamReader — DECLARES_METHOD → codecs.StreamReader.readline (Runtime class dictionary)
- codecs.StreamReader — DECLARES_METHOD → codecs.StreamReader.readlines (Runtime class dictionary)
- codecs.StreamReader — DECLARES_METHOD → codecs.StreamReader.reset (Runtime class dictionary)
- codecs.StreamReader — DECLARES_METHOD → codecs.StreamReader.seek (Runtime class dictionary)
- codecs.StreamReader — INHERITS → codecs.Codec (Runtime class __bases__)
- codecs.StreamRecoder — DECLARES_METHOD → codecs.StreamRecoder.next (Runtime class dictionary)
- codecs.StreamRecoder — DECLARES_METHOD → codecs.StreamRecoder.read (Runtime class dictionary)
- codecs.StreamRecoder — DECLARES_METHOD → codecs.StreamRecoder.readline (Runtime class dictionary)
- codecs.StreamRecoder — DECLARES_METHOD → codecs.StreamRecoder.readlines (Runtime class dictionary)
- codecs.StreamRecoder — DECLARES_METHOD → codecs.StreamRecoder.reset (Runtime class dictionary)
- codecs.StreamRecoder — DECLARES_METHOD → codecs.StreamRecoder.write (Runtime class dictionary)
- codecs.StreamRecoder — DECLARES_METHOD → codecs.StreamRecoder.writelines (Runtime class dictionary)
- codecs.StreamWriter — DECLARES_METHOD → codecs.StreamWriter.reset (Runtime class dictionary)
- codecs.StreamWriter — DECLARES_METHOD → codecs.StreamWriter.seek (Runtime class dictionary)
- codecs.StreamWriter — DECLARES_METHOD → codecs.StreamWriter.write (Runtime class dictionary)
- codecs.StreamWriter — DECLARES_METHOD → codecs.StreamWriter.writelines (Runtime class dictionary)
- codecs.StreamWriter — INHERITS → codecs.Codec (Runtime class __bases__)
- codecs — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:59Z | runtime_introspection | Read-only REPL inventory: 132 symbols and 54 relationships.
