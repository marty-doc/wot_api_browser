# xml.sax runtime API

- Module: xml.sax
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:31Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### xml.sax

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ContentHandler", 
    "ErrorHandler", 
    "InputSource", 
    "SAXException", 
    "SAXNotRecognizedException", 
    "SAXNotSupportedException", 
    "SAXParseException", 
    "SAXReaderNotAvailable", 
    "_create_parser", 
    "_exceptions", 
    "_false", 
    "_key", 
    "default_parser_list", 
    "expatreader", 
    "handler", 
    "make_parser", 
    "parse", 
    "parseString", 
    "saxutils", 
    "xmlreader"
  ]
}

### xml.sax.ContentHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "characters", 
    "endDocument", 
    "endElement", 
    "endElementNS", 
    "endPrefixMapping", 
    "ignorableWhitespace", 
    "processingInstruction", 
    "setDocumentLocator", 
    "skippedEntity", 
    "startDocument", 
    "startElement", 
    "startElementNS", 
    "startPrefixMapping"
  ], 
  "bases": []
}

### xml.sax.ContentHandler.characters

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.ignorableWhitespace

- Kind: method
- Signature: (self, whitespace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.setDocumentLocator

- Kind: method
- Signature: (self, locator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.skippedEntity

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ContentHandler.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler"
}

### xml.sax.ErrorHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "error", 
    "fatalError", 
    "warning"
  ], 
  "bases": []
}

### xml.sax.ErrorHandler.error

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ErrorHandler"
}

### xml.sax.ErrorHandler.fatalError

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ErrorHandler"
}

### xml.sax.ErrorHandler.warning

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ErrorHandler"
}

### xml.sax.InputSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "getByteStream", 
    "getCharacterStream", 
    "getEncoding", 
    "getPublicId", 
    "getSystemId", 
    "setByteStream", 
    "setCharacterStream", 
    "setEncoding", 
    "setPublicId", 
    "setSystemId"
  ], 
  "bases": []
}

### xml.sax.InputSource.getByteStream

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.getCharacterStream

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.getEncoding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.setByteStream

- Kind: method
- Signature: (self, bytefile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.setCharacterStream

- Kind: method
- Signature: (self, charfile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.setEncoding

- Kind: method
- Signature: (self, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.setPublicId

- Kind: method
- Signature: (self, public_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.InputSource.setSystemId

- Kind: method
- Signature: (self, system_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource"
}

### xml.sax.SAXException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getException", 
    "getMessage"
  ], 
  "bases": [
    "exceptions.Exception"
  ]
}

### xml.sax.SAXException.getException

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXException"
}

### xml.sax.SAXException.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXException"
}

### xml.sax.SAXNotRecognizedException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "xml.sax._exceptions.SAXException"
  ]
}

### xml.sax.SAXNotSupportedException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "xml.sax._exceptions.SAXException"
  ]
}

### xml.sax.SAXParseException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getColumnNumber", 
    "getLineNumber", 
    "getPublicId", 
    "getSystemId"
  ], 
  "bases": [
    "xml.sax._exceptions.SAXException"
  ]
}

### xml.sax.SAXParseException.getColumnNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXParseException"
}

### xml.sax.SAXParseException.getLineNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXParseException"
}

### xml.sax.SAXParseException.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXParseException"
}

### xml.sax.SAXParseException.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXParseException"
}

### xml.sax.SAXReaderNotAvailable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "xml.sax._exceptions.SAXNotSupportedException"
  ]
}

### xml.sax._create_parser

- Kind: function
- Signature: (parser_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xml.sax._false

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### xml.sax._key

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.make_parser

- Kind: function
- Signature: (parser_list=[])
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xml.sax.parse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xml.sax.parseString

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

- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.characters (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.endDocument (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.endElement (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.endElementNS (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.endPrefixMapping (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.ignorableWhitespace (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.processingInstruction (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.setDocumentLocator (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.skippedEntity (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.startDocument (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.startElement (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.startElementNS (Runtime class dictionary)
- xml.sax.ContentHandler — DECLARES_METHOD → xml.sax.ContentHandler.startPrefixMapping (Runtime class dictionary)
- xml.sax.ErrorHandler — DECLARES_METHOD → xml.sax.ErrorHandler.error (Runtime class dictionary)
- xml.sax.ErrorHandler — DECLARES_METHOD → xml.sax.ErrorHandler.fatalError (Runtime class dictionary)
- xml.sax.ErrorHandler — DECLARES_METHOD → xml.sax.ErrorHandler.warning (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.getByteStream (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.getCharacterStream (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.getEncoding (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.getPublicId (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.getSystemId (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.setByteStream (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.setCharacterStream (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.setEncoding (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.setPublicId (Runtime class dictionary)
- xml.sax.InputSource — DECLARES_METHOD → xml.sax.InputSource.setSystemId (Runtime class dictionary)
- xml.sax.SAXException — DECLARES_METHOD → xml.sax.SAXException.getException (Runtime class dictionary)
- xml.sax.SAXException — DECLARES_METHOD → xml.sax.SAXException.getMessage (Runtime class dictionary)
- xml.sax.SAXException — INHERITS → exceptions.Exception (Runtime class __bases__)
- xml.sax.SAXNotRecognizedException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.SAXNotSupportedException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.SAXParseException — DECLARES_METHOD → xml.sax.SAXParseException.getColumnNumber (Runtime class dictionary)
- xml.sax.SAXParseException — DECLARES_METHOD → xml.sax.SAXParseException.getLineNumber (Runtime class dictionary)
- xml.sax.SAXParseException — DECLARES_METHOD → xml.sax.SAXParseException.getPublicId (Runtime class dictionary)
- xml.sax.SAXParseException — DECLARES_METHOD → xml.sax.SAXParseException.getSystemId (Runtime class dictionary)
- xml.sax.SAXParseException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.SAXReaderNotAvailable — INHERITS → xml.sax._exceptions.SAXNotSupportedException (Runtime class __bases__)
- xml.sax — IMPORTS → xml.sax._exceptions (Runtime module namespace reference)
- xml.sax — IMPORTS → xml.sax.expatreader (Runtime module namespace reference)
- xml.sax — IMPORTS → xml.sax.handler (Runtime module namespace reference)
- xml.sax — IMPORTS → xml.sax.saxutils (Runtime module namespace reference)
- xml.sax — IMPORTS → xml.sax.xmlreader (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:31Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 42 relationships.
