# xml.sax.handler runtime API

- Module: xml.sax.handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:31Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### xml.sax.handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ContentHandler", 
    "DTDHandler", 
    "EntityResolver", 
    "ErrorHandler", 
    "all_features", 
    "all_properties", 
    "feature_external_ges", 
    "feature_external_pes", 
    "feature_namespace_prefixes", 
    "feature_namespaces", 
    "feature_string_interning", 
    "feature_validation", 
    "property_declaration_handler", 
    "property_dom_node", 
    "property_encoding", 
    "property_interning_dict", 
    "property_lexical_handler", 
    "property_xml_string", 
    "version"
  ]
}

### xml.sax.handler.ContentHandler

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

### xml.sax.handler.ContentHandler.characters

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.ignorableWhitespace

- Kind: method
- Signature: (self, whitespace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.setDocumentLocator

- Kind: method
- Signature: (self, locator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.skippedEntity

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.ContentHandler.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler"
}

### xml.sax.handler.DTDHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "notationDecl", 
    "unparsedEntityDecl"
  ], 
  "bases": []
}

### xml.sax.handler.DTDHandler.notationDecl

- Kind: method
- Signature: (self, name, publicId, systemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.DTDHandler"
}

### xml.sax.handler.DTDHandler.unparsedEntityDecl

- Kind: method
- Signature: (self, name, publicId, systemId, ndata)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.DTDHandler"
}

### xml.sax.handler.EntityResolver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "resolveEntity"
  ], 
  "bases": []
}

### xml.sax.handler.EntityResolver.resolveEntity

- Kind: method
- Signature: (self, publicId, systemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.EntityResolver"
}

### xml.sax.handler.ErrorHandler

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

### xml.sax.handler.ErrorHandler.error

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ErrorHandler"
}

### xml.sax.handler.ErrorHandler.fatalError

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ErrorHandler"
}

### xml.sax.handler.ErrorHandler.warning

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ErrorHandler"
}

### xml.sax.handler.feature_external_ges

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.feature_external_pes

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.feature_namespace_prefixes

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.feature_namespaces

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.feature_string_interning

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.feature_validation

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.property_declaration_handler

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.property_dom_node

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.property_encoding

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.property_interning_dict

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.property_lexical_handler

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.property_xml_string

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.handler.version

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.characters (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.endDocument (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.endElement (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.endElementNS (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.endPrefixMapping (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.ignorableWhitespace (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.processingInstruction (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.setDocumentLocator (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.skippedEntity (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.startDocument (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.startElement (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.startElementNS (Runtime class dictionary)
- xml.sax.handler.ContentHandler — DECLARES_METHOD → xml.sax.handler.ContentHandler.startPrefixMapping (Runtime class dictionary)
- xml.sax.handler.DTDHandler — DECLARES_METHOD → xml.sax.handler.DTDHandler.notationDecl (Runtime class dictionary)
- xml.sax.handler.DTDHandler — DECLARES_METHOD → xml.sax.handler.DTDHandler.unparsedEntityDecl (Runtime class dictionary)
- xml.sax.handler.EntityResolver — DECLARES_METHOD → xml.sax.handler.EntityResolver.resolveEntity (Runtime class dictionary)
- xml.sax.handler.ErrorHandler — DECLARES_METHOD → xml.sax.handler.ErrorHandler.error (Runtime class dictionary)
- xml.sax.handler.ErrorHandler — DECLARES_METHOD → xml.sax.handler.ErrorHandler.fatalError (Runtime class dictionary)
- xml.sax.handler.ErrorHandler — DECLARES_METHOD → xml.sax.handler.ErrorHandler.warning (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:31Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 19 relationships.
