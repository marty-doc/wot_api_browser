# xml.sax runtime API

- Module: xml.sax
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:58Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### xml.sax

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 13, 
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
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "content"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "qname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.ignorableWhitespace

- Kind: method
- Signature: (self, whitespace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "whitespace"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "target", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.setDocumentLocator

- Kind: method
- Signature: (self, locator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.skippedEntity

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "qname", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ContentHandler.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ContentHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "uri"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ErrorHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "xml.sax.ErrorHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exception"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ErrorHandler.fatalError

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ErrorHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exception"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.ErrorHandler.warning

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.ErrorHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exception"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.getCharacterStream

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.getEncoding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.setByteStream

- Kind: method
- Signature: (self, bytefile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bytefile"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.setCharacterStream

- Kind: method
- Signature: (self, charfile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "charfile"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.setEncoding

- Kind: method
- Signature: (self, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.setPublicId

- Kind: method
- Signature: (self, public_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "public_id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.InputSource.setSystemId

- Kind: method
- Signature: (self, system_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.InputSource", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "system_id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.SAXException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "xml.sax.SAXException", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/_exceptions.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.SAXException.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXException", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/_exceptions.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.SAXNotRecognizedException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 0, 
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
  "attribute_count": 4, 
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
  "owner_class": "xml.sax.SAXParseException", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/_exceptions.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.SAXParseException.getLineNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXParseException", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/_exceptions.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.SAXParseException.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXParseException", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/_exceptions.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.SAXParseException.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.SAXParseException", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/_exceptions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.SAXReaderNotAvailable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parser_name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parser_list"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/xml/sax/__init__.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.parse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "source", 
      "handler", 
      "errorHandler"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.instance>"
    ], 
    "filename": "scripts/common/Lib/xml/sax/__init__.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.parseString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "string", 
      "handler", 
      "errorHandler"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.instance>"
    ], 
    "filename": "scripts/common/Lib/xml/sax/__init__.py", 
    "first_line": 35, 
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

- 2026-12-17T13:15:58Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 42 relationships.
