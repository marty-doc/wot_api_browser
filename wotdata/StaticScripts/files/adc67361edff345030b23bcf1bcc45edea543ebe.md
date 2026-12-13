# Static script analysis

- Source: scripts/common/Lib/encodings/iso8859_13.pyc
- Source type: loose
- Package: 
- SHA-1: 6e10240c84de07285cf98f50bce5a9f164885503
- Status: **BYTECODE_DECOMPILED**
- Module: iso8859_13

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Codec — class (line 4)
  - Bases: codecs.Codec
- Codec.encode — method (line 6)
  - Arguments: self; input; errors
  - Defaults: Str(s='strict')
- Codec.decode — method (line 9)
  - Arguments: self; input; errors
  - Defaults: Str(s='strict')
- IncrementalEncoder — class (line 13)
  - Bases: codecs.IncrementalEncoder
- IncrementalEncoder.encode — method (line 15)
  - Arguments: self; input; final
  - Defaults: Name(id='False', ctx=Load())
- IncrementalDecoder — class (line 19)
  - Bases: codecs.IncrementalDecoder
- IncrementalDecoder.decode — method (line 21)
  - Arguments: self; input; final
  - Defaults: Name(id='False', ctx=Load())
- StreamWriter — class (line 25)
  - Bases: Codec; codecs.StreamWriter
- StreamReader — class (line 29)
  - Bases: Codec; codecs.StreamReader
- getregentry — function (line 33)
- decoding_table — assignment (line 37)
- encoding_table — assignment (line 38)

## Imports and inheritance

- iso8859_13 -> codecs (IMPORTS, line 2)
- iso8859_13.Codec -> codecs.Codec (INHERITS, line 4)
- iso8859_13.IncrementalEncoder -> codecs.IncrementalEncoder (INHERITS, line 13)
- iso8859_13.IncrementalDecoder -> codecs.IncrementalDecoder (INHERITS, line 19)
- iso8859_13.StreamWriter -> Codec (INHERITS, line 25)
- iso8859_13.StreamWriter -> codecs.StreamWriter (INHERITS, line 25)
- iso8859_13.StreamReader -> Codec (INHERITS, line 29)
- iso8859_13.StreamReader -> codecs.StreamReader (INHERITS, line 29)

## Function and method calls

- Codec.encode -> codecs.charmap_encode (line 7)
- Codec.decode -> codecs.charmap_decode (line 10)
- IncrementalEncoder.encode -> codecs.charmap_encode (line 16)
- IncrementalDecoder.decode -> codecs.charmap_decode (line 22)
- getregentry -> codecs.CodecInfo (line 34)
- getregentry -> Codec (line 34)
- getregentry -> Codec (line 34)
- iso8859_13 -> codecs.charmap_build (line 38)

## Attribute access

- codecs.charmap_encode [LOAD] (line 7)
- codecs.charmap_decode [LOAD] (line 10)
- codecs.charmap_encode [LOAD] (line 16)
- self.errors [LOAD] (line 16)
- codecs.charmap_decode [LOAD] (line 22)
- self.errors [LOAD] (line 22)
- codecs.CodecInfo [LOAD] (line 34)
- Codec().encode [LOAD] (line 34)
- Codec().decode [LOAD] (line 34)
- codecs.charmap_build [LOAD] (line 38)

## Control flow and exception handling

- RETURN in Codec.encode (line 7)
- RETURN in Codec.decode (line 10)
- RETURN in IncrementalEncoder.encode (line 16)
- RETURN in IncrementalDecoder.decode (line 22)
- RETURN in getregentry (line 34)

## Name references

- codecs in Codec.encode (line 7)
- input in Codec.encode (line 7)
- errors in Codec.encode (line 7)
- encoding_table in Codec.encode (line 7)
- codecs in Codec.decode (line 10)
- input in Codec.decode (line 10)
- errors in Codec.decode (line 10)
- decoding_table in Codec.decode (line 10)
- codecs in IncrementalEncoder.encode (line 16)
- input in IncrementalEncoder.encode (line 16)
- self in IncrementalEncoder.encode (line 16)
- encoding_table in IncrementalEncoder.encode (line 16)
- codecs in IncrementalDecoder.decode (line 22)
- input in IncrementalDecoder.decode (line 22)
- self in IncrementalDecoder.decode (line 22)
- decoding_table in IncrementalDecoder.decode (line 22)
- codecs in getregentry (line 34)
- Codec in getregentry (line 34)
- Codec in getregentry (line 34)
- IncrementalEncoder in getregentry (line 34)
- IncrementalDecoder in getregentry (line 34)
- StreamReader in getregentry (line 34)
- StreamWriter in getregentry (line 34)
- codecs in iso8859_13 (line 38)
- decoding_table in iso8859_13 (line 38)
