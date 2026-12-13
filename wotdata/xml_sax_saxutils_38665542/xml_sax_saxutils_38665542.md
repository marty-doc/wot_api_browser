# xml.sax.saxutils runtime API

- Module: xml.sax.saxutils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:31Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### xml.sax.saxutils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "attribute_count": 30, 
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
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.error

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.fatalError

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.getFeature

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.getParent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.getProperty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.ignorableWhitespace

- Kind: method
- Signature: (self, chars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.notationDecl

- Kind: method
- Signature: (self, name, publicId, systemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.parse

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.resolveEntity

- Kind: method
- Signature: (self, publicId, systemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.setDocumentLocator

- Kind: method
- Signature: (self, locator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.setFeature

- Kind: method
- Signature: (self, name, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.setLocale

- Kind: method
- Signature: (self, locale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.setProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.skippedEntity

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.unparsedEntityDecl

- Kind: method
- Signature: (self, name, publicId, systemId, ndata)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLFilterBase.warning

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLFilterBase"
}

### xml.sax.saxutils.XMLGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.characters

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.ignorableWhitespace

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils.XMLGenerator.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.saxutils.XMLGenerator"
}

### xml.sax.saxutils._UnbufferedTextIOWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "xml.sax.saxutils._UnbufferedTextIOWrapper"
}

### xml.sax.saxutils._gettextwriter

- Kind: function
- Signature: (out, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xml.sax.saxutils.escape

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xml.sax.saxutils.prepare_input_source

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xml.sax.saxutils.quoteattr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xml.sax.saxutils.unescape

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

- 2026-12-13T12:38:31Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 51 relationships.
