# xml.sax.saxutils runtime API

- Module: xml.sax.saxutils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:59Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### xml.sax.saxutils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "XMLFilterBase", 
    "XMLGenerator", 
    "_StringTypes", 
    "_UnbufferedTextIOWrapper", 
    "_gettextwriter", 
    "escape", 
    "handler", 
    "io", 
    "os", 
    "prepare_input_source", 
    "quoteattr", 
    "sys", 
    "types", 
    "unescape", 
    "urllib", 
    "urlparse", 
    "xmlreader"
  ]
}

### xml.sax.saxutils.XMLFilterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "characters", 
    "endDocument", 
    "endElement", 
    "endElementNS", 
    "endPrefixMapping", 
    "error", 
    "fatalError", 
    "getFeature", 
    "getParent", 
    "getProperty", 
    "ignorableWhitespace", 
    "notationDecl", 
    "parse", 
    "processingInstruction", 
    "resolveEntity", 
    "setDocumentLocator", 
    "setFeature", 
    "setLocale", 
    "setParent", 
    "setProperty", 
    "skippedEntity", 
    "startDocument", 
    "startElement", 
    "startElementNS", 
    "startPrefixMapping", 
    "unparsedEntityDecl", 
    "warning"
  ], 
  "bases": [
    "xml.sax.xmlreader.XMLReader"
  ]
}

### xml.sax.saxutils.XMLFilterBase.characters

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "content"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "qname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.error

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exception"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.fatalError

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exception"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.getFeature

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.getParent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.getProperty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.ignorableWhitespace

- Kind: method
- Signature: (self, chars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chars"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.notationDecl

- Kind: method
- Signature: (self, name, publicId, systemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "publicId", 
      "systemId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.parse

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "target", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.resolveEntity

- Kind: method
- Signature: (self, publicId, systemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "publicId", 
      "systemId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.setDocumentLocator

- Kind: method
- Signature: (self, locator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.setFeature

- Kind: method
- Signature: (self, name, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.setLocale

- Kind: method
- Signature: (self, locale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locale"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.setProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.skippedEntity

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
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
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "uri"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.unparsedEntityDecl

- Kind: method
- Signature: (self, name, publicId, systemId, ndata)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "publicId", 
      "systemId", 
      "ndata"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLFilterBase.warning

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exception"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_qname", 
    "characters", 
    "endDocument", 
    "endElement", 
    "endElementNS", 
    "endPrefixMapping", 
    "ignorableWhitespace", 
    "processingInstruction", 
    "startDocument", 
    "startElement", 
    "startElementNS", 
    "startPrefixMapping"
  ], 
  "bases": [
    "xml.sax.handler.ContentHandler"
  ]
}

### xml.sax.saxutils.XMLGenerator._qname

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.characters

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "content"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "qname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.ignorableWhitespace

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "content"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "target", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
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
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.XMLGenerator.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "uri"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils._UnbufferedTextIOWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "_io.TextIOWrapper"
  ]
}

### xml.sax.saxutils._UnbufferedTextIOWrapper.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils._UnbufferedTextIOWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils._gettextwriter

- Kind: function
- Signature: (out, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "out", 
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.escape

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "entities"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.prepare_input_source

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "source", 
      "base"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.quoteattr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "entities"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.saxutils.unescape

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "entities"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 39, 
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

- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.characters (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.endDocument (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.endElement (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.endElementNS (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.endPrefixMapping (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.error (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.fatalError (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.getFeature (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.getParent (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.getProperty (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.ignorableWhitespace (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.notationDecl (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.parse (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.processingInstruction (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.resolveEntity (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.setDocumentLocator (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.setFeature (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.setLocale (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.setParent (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.setProperty (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.skippedEntity (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.startDocument (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.startElement (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.startElementNS (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.startPrefixMapping (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.unparsedEntityDecl (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — DECLARES_METHOD → xml.sax.saxutils.XMLFilterBase.warning (Runtime class dictionary)
- xml.sax.saxutils.XMLFilterBase — INHERITS → xml.sax.xmlreader.XMLReader (Runtime class __bases__)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator._qname (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.characters (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.endDocument (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.endElement (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.endElementNS (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.endPrefixMapping (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.ignorableWhitespace (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.processingInstruction (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.startDocument (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.startElement (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.startElementNS (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — DECLARES_METHOD → xml.sax.saxutils.XMLGenerator.startPrefixMapping (Runtime class dictionary)
- xml.sax.saxutils.XMLGenerator — INHERITS → xml.sax.handler.ContentHandler (Runtime class __bases__)
- xml.sax.saxutils._UnbufferedTextIOWrapper — DECLARES_METHOD → xml.sax.saxutils._UnbufferedTextIOWrapper.write (Runtime class dictionary)
- xml.sax.saxutils._UnbufferedTextIOWrapper — INHERITS → _io.TextIOWrapper (Runtime class __bases__)
- xml.sax.saxutils — IMPORTS → io (Runtime module namespace reference)
- xml.sax.saxutils — IMPORTS → os (Runtime module namespace reference)
- xml.sax.saxutils — IMPORTS → sys (Runtime module namespace reference)
- xml.sax.saxutils — IMPORTS → types (Runtime module namespace reference)
- xml.sax.saxutils — IMPORTS → urllib (Runtime module namespace reference)
- xml.sax.saxutils — IMPORTS → urlparse (Runtime module namespace reference)
- xml.sax.saxutils — IMPORTS → xml.sax.handler (Runtime module namespace reference)
- xml.sax.saxutils — IMPORTS → xml.sax.xmlreader (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:59Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 51 relationships.
