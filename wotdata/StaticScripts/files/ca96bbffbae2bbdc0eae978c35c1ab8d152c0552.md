# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/backports/email/parser.pyc
- Source type: loose
- Package: 
- SHA-1: 2521f94c91170b7b32936d6b996450d9af7f06a0
- Status: **BYTECODE_DECOMPILED**
- Module: parser

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 5)
- Parser — class (line 15)
  - Bases: object
- Parser.__init__ — method (line 17)
  - Arguments: self; _class
  - Defaults: Name(id='Message', ctx=Load())
- Parser.__init__.policy — assignment (line 19)
- Parser.__init__.policy — assignment (line 22)
- Parser.parse — method (line 26)
  - Arguments: self; fp; headersonly
  - Defaults: Name(id='False', ctx=Load())
- Parser.parse.feedparser — assignment (line 27)
- Parser.parse.data — assignment (line 31)
- Parser.parsestr — method (line 38)
  - Arguments: self; text; headersonly
  - Defaults: Name(id='False', ctx=Load())
- HeaderParser — class (line 42)
  - Bases: Parser
- HeaderParser.parse — method (line 44)
  - Arguments: self; fp; headersonly
  - Defaults: Name(id='True', ctx=Load())
- HeaderParser.parsestr — method (line 47)
  - Arguments: self; text; headersonly
  - Defaults: Name(id='True', ctx=Load())
- BytesParser — class (line 51)
  - Bases: object
- BytesParser.__init__ — method (line 53)
  - Arguments: self
- BytesParser.parse — method (line 56)
  - Arguments: self; fp; headersonly
  - Defaults: Name(id='False', ctx=Load())
- BytesParser.parse.fp — assignment (line 57)
- BytesParser.parsebytes — method (line 61)
  - Arguments: self; text; headersonly
  - Defaults: Name(id='False', ctx=Load())
- BytesParser.parsebytes.text — assignment (line 62)
- BytesHeaderParser — class (line 66)
  - Bases: BytesParser
- BytesHeaderParser.parse — method (line 68)
  - Arguments: self; fp; headersonly
  - Defaults: Name(id='True', ctx=Load())
- BytesHeaderParser.parsebytes — method (line 71)
  - Arguments: self; text; headersonly
  - Defaults: Name(id='True', ctx=Load())

## Imports and inheritance

- parser -> __future__ (IMPORTS, line 2)
- parser -> __future__ (IMPORTS, line 3)
- parser -> __future__ (IMPORTS, line 4)
- parser -> warnings (IMPORTS, line 9)
- parser -> io (IMPORTS, line 10)
- parser -> future.backports.email.feedparser (IMPORTS, line 11)
- parser -> future.backports.email.message (IMPORTS, line 12)
- parser -> future.backports.email._policybase (IMPORTS, line 13)
- parser.Parser -> object (INHERITS, line 15)
- parser.HeaderParser -> Parser (INHERITS, line 42)
- parser.BytesParser -> object (INHERITS, line 51)
- parser.BytesHeaderParser -> BytesParser (INHERITS, line 66)

## Function and method calls

- Parser.parse -> FeedParser (line 27)
- Parser.parse -> feedparser._set_headersonly (line 29)
- Parser.parse -> fp.read (line 31)
- Parser.parse -> feedparser.feed (line 34)
- Parser.parse -> feedparser.close (line 36)
- Parser.parsestr -> self.parse (line 39)
- Parser.parsestr -> StringIO (line 39)
- HeaderParser.parse -> Parser.parse (line 45)
- HeaderParser.parsestr -> Parser.parsestr (line 48)
- BytesParser.__init__ -> Parser (line 54)
- BytesParser.parse -> TextIOWrapper (line 57)
- BytesParser.parse -> self.parser.parse (line 59)
- BytesParser.parsebytes -> text.decode (line 62)
- BytesParser.parsebytes -> self.parser.parsestr (line 63)
- BytesHeaderParser.parse -> BytesParser.parse (line 69)
- BytesHeaderParser.parsebytes -> BytesParser.parsebytes (line 72)

## Attribute access

- self._class [STORE] (line 23)
- self.policy [STORE] (line 24)
- self._class [LOAD] (line 27)
- self.policy [LOAD] (line 27)
- feedparser._set_headersonly [LOAD] (line 29)
- fp.read [LOAD] (line 31)
- feedparser.feed [LOAD] (line 34)
- feedparser.close [LOAD] (line 36)
- self.parse [LOAD] (line 39)
- Parser.parse [LOAD] (line 45)
- Parser.parsestr [LOAD] (line 48)
- self.parser [STORE] (line 54)
- self.parser.parse [LOAD] (line 59)
- self.parser [LOAD] (line 59)
- text.decode [LOAD] (line 62)
- self.parser.parsestr [LOAD] (line 63)
- self.parser [LOAD] (line 63)
- BytesParser.parse [LOAD] (line 69)
- BytesParser.parsebytes [LOAD] (line 72)

## Control flow and exception handling

- IF in Parser.__init__ (line 18)
- DELETE in Parser.__init__ (line 20)
- ATTRIBUTE_ASSIGNMENT in Parser.__init__ (line 23)
- ATTRIBUTE_ASSIGNMENT in Parser.__init__ (line 24)
- IF in Parser.parse (line 28)
- WHILE in Parser.parse (line 30)
- IF in Parser.parse (line 32)
- RETURN in Parser.parse (line 36)
- RETURN in Parser.parsestr (line 39)
- RETURN in HeaderParser.parse (line 45)
- RETURN in HeaderParser.parsestr (line 48)
- ATTRIBUTE_ASSIGNMENT in BytesParser.__init__ (line 54)
- WITH in BytesParser.parse (line 58)
- RETURN in BytesParser.parse (line 59)
- RETURN in BytesParser.parsebytes (line 63)
- RETURN in BytesHeaderParser.parse (line 69)
- RETURN in BytesHeaderParser.parsebytes (line 72)

## Name references

- _3to2kwargs in Parser.__init__ (line 18)
- _3to2kwargs in Parser.__init__ (line 19)
- _3to2kwargs in Parser.__init__ (line 20)
- compat32 in Parser.__init__ (line 22)
- self in Parser.__init__ (line 23)
- _class in Parser.__init__ (line 23)
- self in Parser.__init__ (line 24)
- policy in Parser.__init__ (line 24)
- FeedParser in Parser.parse (line 27)
- self in Parser.parse (line 27)
- self in Parser.parse (line 27)
- headersonly in Parser.parse (line 28)
- feedparser in Parser.parse (line 29)
- True in Parser.parse (line 30)
- fp in Parser.parse (line 31)
- data in Parser.parse (line 32)
- feedparser in Parser.parse (line 34)
- data in Parser.parse (line 34)
- feedparser in Parser.parse (line 36)
- self in Parser.parsestr (line 39)
- StringIO in Parser.parsestr (line 39)
- text in Parser.parsestr (line 39)
- headersonly in Parser.parsestr (line 39)
- Parser in HeaderParser.parse (line 45)
- self in HeaderParser.parse (line 45)
- fp in HeaderParser.parse (line 45)
- True in HeaderParser.parse (line 45)
- Parser in HeaderParser.parsestr (line 48)
- self in HeaderParser.parsestr (line 48)
- text in HeaderParser.parsestr (line 48)
- True in HeaderParser.parsestr (line 48)
- self in BytesParser.__init__ (line 54)
- Parser in BytesParser.__init__ (line 54)
- args in BytesParser.__init__ (line 54)
- kw in BytesParser.__init__ (line 54)
- TextIOWrapper in BytesParser.parse (line 57)
- fp in BytesParser.parse (line 57)
- fp in BytesParser.parse (line 58)
- self in BytesParser.parse (line 59)
- fp in BytesParser.parse (line 59)
- headersonly in BytesParser.parse (line 59)
- text in BytesParser.parsebytes (line 62)
- self in BytesParser.parsebytes (line 63)
- text in BytesParser.parsebytes (line 63)
- headersonly in BytesParser.parsebytes (line 63)
- BytesParser in BytesHeaderParser.parse (line 69)
- self in BytesHeaderParser.parse (line 69)
- fp in BytesHeaderParser.parse (line 69)
- True in BytesHeaderParser.parse (line 69)
- BytesParser in BytesHeaderParser.parsebytes (line 72)
- self in BytesHeaderParser.parsebytes (line 72)
- text in BytesHeaderParser.parsebytes (line 72)
- True in BytesHeaderParser.parsebytes (line 72)
