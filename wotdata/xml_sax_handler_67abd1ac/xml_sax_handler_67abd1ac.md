# xml.sax.handler runtime API

- Module: xml.sax.handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:59Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### xml.sax.handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### xml.sax.handler.ContentHandler.characters

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.ignorableWhitespace

- Kind: method
- Signature: (self, whitespace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.setDocumentLocator

- Kind: method
- Signature: (self, locator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.skippedEntity

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.ContentHandler.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ContentHandler", 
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

### xml.sax.handler.DTDHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "xml.sax.handler.DTDHandler", 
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
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.handler.DTDHandler.unparsedEntityDecl

- Kind: method
- Signature: (self, name, publicId, systemId, ndata)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.DTDHandler", 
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
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.handler.EntityResolver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "xml.sax.handler.EntityResolver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "publicId", 
      "systemId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/handler.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.handler.ErrorHandler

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

### xml.sax.handler.ErrorHandler.error

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ErrorHandler", 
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

### xml.sax.handler.ErrorHandler.fatalError

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ErrorHandler", 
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

### xml.sax.handler.ErrorHandler.warning

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.handler.ErrorHandler", 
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

- 2026-12-17T13:15:59Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 19 relationships.
