# codecs runtime API

- Module: codecs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:35Z
- Symbols: 132
- Resources: 0

## Runtime symbols

### codecs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 94, 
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
  "attribute_count": 8, 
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
  "owner_class": "codecs.BufferedIncrementalDecoder"
}

### codecs.BufferedIncrementalDecoder.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder"
}

### codecs.BufferedIncrementalDecoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder"
}

### codecs.BufferedIncrementalDecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder"
}

### codecs.BufferedIncrementalDecoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalDecoder"
}

### codecs.BufferedIncrementalEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "codecs.BufferedIncrementalEncoder"
}

### codecs.BufferedIncrementalEncoder.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder"
}

### codecs.BufferedIncrementalEncoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder"
}

### codecs.BufferedIncrementalEncoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder"
}

### codecs.BufferedIncrementalEncoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.BufferedIncrementalEncoder"
}

### codecs.Codec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "codecs.Codec"
}

### codecs.Codec.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.Codec"
}

### codecs.CodecInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "callable": true
}

### codecs.IncrementalDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "codecs.IncrementalDecoder"
}

### codecs.IncrementalDecoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalDecoder"
}

### codecs.IncrementalDecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalDecoder"
}

### codecs.IncrementalDecoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalDecoder"
}

### codecs.IncrementalEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "codecs.IncrementalEncoder"
}

### codecs.IncrementalEncoder.getstate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalEncoder"
}

### codecs.IncrementalEncoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalEncoder"
}

### codecs.IncrementalEncoder.setstate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.IncrementalEncoder"
}

### codecs.StreamReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "codecs.StreamReader"
}

### codecs.StreamReader.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader"
}

### codecs.StreamReader.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader"
}

### codecs.StreamReader.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader"
}

### codecs.StreamReader.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader"
}

### codecs.StreamReader.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader"
}

### codecs.StreamReader.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReader"
}

### codecs.StreamReaderWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "codecs.StreamReaderWriter"
}

### codecs.StreamReaderWriter.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter"
}

### codecs.StreamReaderWriter.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter"
}

### codecs.StreamReaderWriter.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter"
}

### codecs.StreamReaderWriter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter"
}

### codecs.StreamReaderWriter.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter"
}

### codecs.StreamReaderWriter.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter"
}

### codecs.StreamReaderWriter.writelines

- Kind: method
- Signature: (self, list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamReaderWriter"
}

### codecs.StreamRecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "codecs.StreamRecoder"
}

### codecs.StreamRecoder.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder"
}

### codecs.StreamRecoder.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder"
}

### codecs.StreamRecoder.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder"
}

### codecs.StreamRecoder.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder"
}

### codecs.StreamRecoder.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder"
}

### codecs.StreamRecoder.writelines

- Kind: method
- Signature: (self, list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamRecoder"
}

### codecs.StreamWriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "codecs.StreamWriter"
}

### codecs.StreamWriter.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamWriter"
}

### codecs.StreamWriter.write

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamWriter"
}

### codecs.StreamWriter.writelines

- Kind: method
- Signature: (self, list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "codecs.StreamWriter"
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
  "callable": true
}

### codecs.ascii_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.backslashreplace_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'backslashreplace' error handling, which replaces an unencodable character with a backslashed escape sequence.

Attributes JSON:
{
  "callable": true
}

### codecs.charbuffer_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.charmap_build

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.charmap_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.charmap_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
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
  "callable": true
}

### codecs.escape_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.escape_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.getdecoder

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.getencoder

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.getincrementaldecoder

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.getincrementalencoder

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.getreader

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.getwriter

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.ignore_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'ignore' error handling, which ignores malformed data and continues.

Attributes JSON:
{
  "callable": true
}

### codecs.iterdecode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.iterencode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.latin_1_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.latin_1_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.lookup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lookup(encoding) -> CodecInfo

Looks up a codec tuple in the Python codec registry and returns
a CodecInfo object.

Attributes JSON:
{
  "callable": true
}

### codecs.lookup_error

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lookup_error(errors) -> handler

Return the error handler for the specified error handling name
or raise a LookupError, if no handler exists under this name.

Attributes JSON:
{
  "callable": true
}

### codecs.make_encoding_map

- Kind: function
- Signature: (decoding_map)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.make_identity_dict

- Kind: function
- Signature: (rng)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.mbcs_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.mbcs_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.raw_unicode_escape_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.raw_unicode_escape_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.readbuffer_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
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
  "callable": true
}

### codecs.replace_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'replace' error handling, which replaces malformed data with a replacement marker.

Attributes JSON:
{
  "callable": true
}

### codecs.strict_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'strict' error handling, which raises a UnicodeError on coding errors.

Attributes JSON:
{
  "callable": true
}

### codecs.unicode_escape_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.unicode_escape_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.unicode_internal_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.unicode_internal_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_16_be_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_16_be_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_16_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_16_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_16_ex_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_16_le_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_16_le_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_32_be_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_32_be_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_32_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_32_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_32_ex_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_32_le_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_32_le_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_7_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_7_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_8_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.utf_8_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codecs.xmlcharrefreplace_errors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Implements the 'xmlcharrefreplace' error handling, which replaces an unencodable character with the appropriate XML character reference.

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:38:35Z | runtime_introspection | Read-only REPL inventory: 132 symbols and 54 relationships.
