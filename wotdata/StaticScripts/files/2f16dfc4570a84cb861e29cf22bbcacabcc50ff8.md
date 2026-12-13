# Static script analysis

- Source: scripts/common/Lib/encodings/gb2312.py
- Source type: loose
- Package: 
- SHA-1: cbcdc6b2e8d0eceb02691db65524e3c4aefafcd4
- Status: **SOURCE_PARSED**
- Module: gb2312

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- codec — assignment (line 4)
- Codec — class (line 6)
  - Bases: codecs.Codec
- Codec.encode — assignment (line 7)
- Codec.decode — assignment (line 8)
- IncrementalEncoder — class (line 11)
  - Bases: mbc.MultibyteIncrementalEncoder; codecs.IncrementalEncoder
- IncrementalEncoder.codec — assignment (line 12)
- IncrementalDecoder — class (line 15)
  - Bases: mbc.MultibyteIncrementalDecoder; codecs.IncrementalDecoder
- IncrementalDecoder.codec — assignment (line 16)
- StreamReader — class (line 19)
  - Bases: Codec; mbc.MultibyteStreamReader; codecs.StreamReader
- StreamReader.codec — assignment (line 20)
- StreamWriter — class (line 23)
  - Bases: Codec; mbc.MultibyteStreamWriter; codecs.StreamWriter
- StreamWriter.codec — assignment (line 24)
- getregentry — function (line 27)

## Imports and inheritance

- gb2312 -> _codecs_cn (IMPORTS, line 2)
- gb2312 -> codecs (IMPORTS, line 2)
- gb2312 -> _multibytecodec (IMPORTS, line 3)
- gb2312.Codec -> codecs.Codec (INHERITS, line 6)
- gb2312.IncrementalEncoder -> mbc.MultibyteIncrementalEncoder (INHERITS, line 11)
- gb2312.IncrementalEncoder -> codecs.IncrementalEncoder (INHERITS, line 11)
- gb2312.IncrementalDecoder -> mbc.MultibyteIncrementalDecoder (INHERITS, line 15)
- gb2312.IncrementalDecoder -> codecs.IncrementalDecoder (INHERITS, line 15)
- gb2312.StreamReader -> Codec (INHERITS, line 19)
- gb2312.StreamReader -> mbc.MultibyteStreamReader (INHERITS, line 19)
- gb2312.StreamReader -> codecs.StreamReader (INHERITS, line 19)
- gb2312.StreamWriter -> Codec (INHERITS, line 23)
- gb2312.StreamWriter -> mbc.MultibyteStreamWriter (INHERITS, line 23)
- gb2312.StreamWriter -> codecs.StreamWriter (INHERITS, line 23)

## Function and method calls

- gb2312 -> _codecs_cn.getcodec (line 4)
- getregentry -> codecs.CodecInfo (line 28)
- getregentry -> Codec (line 28)
- getregentry -> Codec (line 28)

## Attribute access

- _codecs_cn.getcodec [LOAD] (line 4)
- codec.encode [LOAD] (line 7)
- codec.decode [LOAD] (line 8)
- codecs.CodecInfo [LOAD] (line 28)
- Codec().encode [LOAD] (line 28)
- Codec().decode [LOAD] (line 28)

## Control flow and exception handling

- RETURN in getregentry (line 28)

## Name references

- _codecs_cn in gb2312 (line 4)
- codec in Codec (line 7)
- codec in Codec (line 8)
- codec in IncrementalEncoder (line 12)
- codec in IncrementalDecoder (line 16)
- codec in StreamReader (line 20)
- codec in StreamWriter (line 24)
- codecs in getregentry (line 28)
- Codec in getregentry (line 28)
- Codec in getregentry (line 28)
- IncrementalEncoder in getregentry (line 28)
- IncrementalDecoder in getregentry (line 28)
- StreamReader in getregentry (line 28)
- StreamWriter in getregentry (line 28)
