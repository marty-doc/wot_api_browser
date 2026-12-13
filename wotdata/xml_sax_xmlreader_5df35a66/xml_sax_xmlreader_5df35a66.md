# xml.sax.xmlreader runtime API

- Module: xml.sax.xmlreader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:31Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### xml.sax.xmlreader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AttributesImpl", 
    "AttributesNSImpl", 
    "IncrementalParser", 
    "InputSource", 
    "Locator", 
    "SAXNotRecognizedException", 
    "SAXNotSupportedException", 
    "XMLReader", 
    "_test", 
    "handler"
  ]
}

### xml.sax.xmlreader.AttributesImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "copy", 
    "get", 
    "getLength", 
    "getNameByQName", 
    "getNames", 
    "getQNameByName", 
    "getQNames", 
    "getType", 
    "getValue", 
    "getValueByQName", 
    "has_key", 
    "items", 
    "keys", 
    "values"
  ], 
  "bases": []
}

### xml.sax.xmlreader.AttributesImpl.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.getLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.getNameByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.getNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.getQNameByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.getQNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.getType

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.getValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.getValueByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.has_key

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesImpl.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesImpl"
}

### xml.sax.xmlreader.AttributesNSImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "copy", 
    "getNameByQName", 
    "getQNameByName", 
    "getQNames", 
    "getValueByQName"
  ], 
  "bases": [
    "xml.sax.xmlreader.AttributesImpl"
  ]
}

### xml.sax.xmlreader.AttributesNSImpl.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesNSImpl"
}

### xml.sax.xmlreader.AttributesNSImpl.getNameByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesNSImpl"
}

### xml.sax.xmlreader.AttributesNSImpl.getQNameByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesNSImpl"
}

### xml.sax.xmlreader.AttributesNSImpl.getQNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesNSImpl"
}

### xml.sax.xmlreader.AttributesNSImpl.getValueByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.AttributesNSImpl"
}

### xml.sax.xmlreader.IncrementalParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "close", 
    "feed", 
    "parse", 
    "prepareParser", 
    "reset"
  ], 
  "bases": [
    "xml.sax.xmlreader.XMLReader"
  ]
}

### xml.sax.xmlreader.IncrementalParser.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.IncrementalParser"
}

### xml.sax.xmlreader.IncrementalParser.feed

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.IncrementalParser"
}

### xml.sax.xmlreader.IncrementalParser.parse

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.IncrementalParser"
}

### xml.sax.xmlreader.IncrementalParser.prepareParser

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.IncrementalParser"
}

### xml.sax.xmlreader.IncrementalParser.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.IncrementalParser"
}

### xml.sax.xmlreader.InputSource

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

### xml.sax.xmlreader.InputSource.getByteStream

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.getCharacterStream

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.getEncoding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.setByteStream

- Kind: method
- Signature: (self, bytefile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.setCharacterStream

- Kind: method
- Signature: (self, charfile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.setEncoding

- Kind: method
- Signature: (self, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.setPublicId

- Kind: method
- Signature: (self, public_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.InputSource.setSystemId

- Kind: method
- Signature: (self, system_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.InputSource"
}

### xml.sax.xmlreader.Locator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getColumnNumber", 
    "getLineNumber", 
    "getPublicId", 
    "getSystemId"
  ], 
  "bases": []
}

### xml.sax.xmlreader.Locator.getColumnNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.Locator"
}

### xml.sax.xmlreader.Locator.getLineNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.Locator"
}

### xml.sax.xmlreader.Locator.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.Locator"
}

### xml.sax.xmlreader.Locator.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.Locator"
}

### xml.sax.xmlreader.SAXNotRecognizedException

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

### xml.sax.xmlreader.SAXNotSupportedException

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

### xml.sax.xmlreader.XMLReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getContentHandler", 
    "getDTDHandler", 
    "getEntityResolver", 
    "getErrorHandler", 
    "getFeature", 
    "getProperty", 
    "parse", 
    "setContentHandler", 
    "setDTDHandler", 
    "setEntityResolver", 
    "setErrorHandler", 
    "setFeature", 
    "setLocale", 
    "setProperty"
  ], 
  "bases": []
}

### xml.sax.xmlreader.XMLReader.getContentHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.getDTDHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.getEntityResolver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.getErrorHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.getFeature

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.getProperty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.parse

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.setContentHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.setDTDHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.setEntityResolver

- Kind: method
- Signature: (self, resolver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.setErrorHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.setFeature

- Kind: method
- Signature: (self, name, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.setLocale

- Kind: method
- Signature: (self, locale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader.XMLReader.setProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.xmlreader.XMLReader"
}

### xml.sax.xmlreader._test

- Kind: function
- Signature: ()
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

- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.copy (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.get (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.getLength (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.getNameByQName (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.getNames (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.getQNameByName (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.getQNames (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.getType (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.getValue (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.getValueByQName (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.has_key (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.items (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.keys (Runtime class dictionary)
- xml.sax.xmlreader.AttributesImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesImpl.values (Runtime class dictionary)
- xml.sax.xmlreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesNSImpl.copy (Runtime class dictionary)
- xml.sax.xmlreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesNSImpl.getNameByQName (Runtime class dictionary)
- xml.sax.xmlreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesNSImpl.getQNameByName (Runtime class dictionary)
- xml.sax.xmlreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesNSImpl.getQNames (Runtime class dictionary)
- xml.sax.xmlreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.xmlreader.AttributesNSImpl.getValueByQName (Runtime class dictionary)
- xml.sax.xmlreader.AttributesNSImpl — INHERITS → xml.sax.xmlreader.AttributesImpl (Runtime class __bases__)
- xml.sax.xmlreader.IncrementalParser — DECLARES_METHOD → xml.sax.xmlreader.IncrementalParser.close (Runtime class dictionary)
- xml.sax.xmlreader.IncrementalParser — DECLARES_METHOD → xml.sax.xmlreader.IncrementalParser.feed (Runtime class dictionary)
- xml.sax.xmlreader.IncrementalParser — DECLARES_METHOD → xml.sax.xmlreader.IncrementalParser.parse (Runtime class dictionary)
- xml.sax.xmlreader.IncrementalParser — DECLARES_METHOD → xml.sax.xmlreader.IncrementalParser.prepareParser (Runtime class dictionary)
- xml.sax.xmlreader.IncrementalParser — DECLARES_METHOD → xml.sax.xmlreader.IncrementalParser.reset (Runtime class dictionary)
- xml.sax.xmlreader.IncrementalParser — INHERITS → xml.sax.xmlreader.XMLReader (Runtime class __bases__)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.getByteStream (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.getCharacterStream (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.getEncoding (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.getPublicId (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.getSystemId (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.setByteStream (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.setCharacterStream (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.setEncoding (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.setPublicId (Runtime class dictionary)
- xml.sax.xmlreader.InputSource — DECLARES_METHOD → xml.sax.xmlreader.InputSource.setSystemId (Runtime class dictionary)
- xml.sax.xmlreader.Locator — DECLARES_METHOD → xml.sax.xmlreader.Locator.getColumnNumber (Runtime class dictionary)
- xml.sax.xmlreader.Locator — DECLARES_METHOD → xml.sax.xmlreader.Locator.getLineNumber (Runtime class dictionary)
- xml.sax.xmlreader.Locator — DECLARES_METHOD → xml.sax.xmlreader.Locator.getPublicId (Runtime class dictionary)
- xml.sax.xmlreader.Locator — DECLARES_METHOD → xml.sax.xmlreader.Locator.getSystemId (Runtime class dictionary)
- xml.sax.xmlreader.SAXNotRecognizedException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.xmlreader.SAXNotSupportedException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.getContentHandler (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.getDTDHandler (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.getEntityResolver (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.getErrorHandler (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.getFeature (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.getProperty (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.parse (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.setContentHandler (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.setDTDHandler (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.setEntityResolver (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.setErrorHandler (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.setFeature (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.setLocale (Runtime class dictionary)
- xml.sax.xmlreader.XMLReader — DECLARES_METHOD → xml.sax.xmlreader.XMLReader.setProperty (Runtime class dictionary)
- xml.sax.xmlreader — IMPORTS → xml.sax.handler (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:31Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 57 relationships.
