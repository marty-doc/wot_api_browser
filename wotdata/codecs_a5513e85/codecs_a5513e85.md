# _codecs runtime API

- Module: _codecs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:30Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### _codecs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ascii_decode", 
    "ascii_encode", 
    "charbuffer_encode", 
    "charmap_build", 
    "charmap_decode", 
    "charmap_encode", 
    "decode", 
    "encode", 
    "escape_decode", 
    "escape_encode", 
    "latin_1_decode", 
    "latin_1_encode", 
    "lookup", 
    "lookup_error", 
    "mbcs_decode", 
    "mbcs_encode", 
    "raw_unicode_escape_decode", 
    "raw_unicode_escape_encode", 
    "readbuffer_encode", 
    "register", 
    "register_error", 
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
    "utf_8_encode"
  ]
}

### _codecs.ascii_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.ascii_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.charbuffer_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.charmap_build

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.charmap_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.charmap_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.decode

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

### _codecs.encode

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

### _codecs.escape_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.escape_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.latin_1_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.latin_1_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.lookup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lookup(encoding) -> CodecInfo

Looks up a codec tuple in the Python codec registry and returns
a CodecInfo object.

Attributes JSON:
{
  "callable": true
}

### _codecs.lookup_error

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lookup_error(errors) -> handler

Return the error handler for the specified error handling name
or raise a LookupError, if no handler exists under this name.

Attributes JSON:
{
  "callable": true
}

### _codecs.mbcs_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.mbcs_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.raw_unicode_escape_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.raw_unicode_escape_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.readbuffer_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.register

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

### _codecs.register_error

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

### _codecs.unicode_escape_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.unicode_escape_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.unicode_internal_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.unicode_internal_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_16_be_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_16_be_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_16_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_16_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_16_ex_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_16_le_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_16_le_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_32_be_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_32_be_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_32_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_32_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_32_ex_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_32_le_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_32_le_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_7_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_7_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_8_decode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _codecs.utf_8_encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:57Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 0 relationships.
