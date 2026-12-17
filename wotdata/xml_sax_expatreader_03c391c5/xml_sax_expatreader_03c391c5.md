# xml.sax.expatreader runtime API

- Module: xml.sax.expatreader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:59Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### xml.sax.expatreader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AttributesImpl", 
    "AttributesNSImpl", 
    "ExpatLocator", 
    "ExpatParser", 
    "SAXException", 
    "SAXNotRecognizedException", 
    "SAXNotSupportedException", 
    "SAXParseException", 
    "SAXReaderNotAvailable", 
    "_ClosedParser", 
    "_mkproxy", 
    "create_parser", 
    "expat", 
    "feature_external_ges", 
    "feature_external_pes", 
    "feature_namespace_prefixes", 
    "feature_namespaces", 
    "feature_string_interning", 
    "feature_validation", 
    "handler", 
    "property_interning_dict", 
    "property_xml_string", 
    "saxutils", 
    "version", 
    "xmlreader"
  ]
}

### xml.sax.expatreader.AttributesImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### xml.sax.expatreader.AttributesImpl.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "alternative"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.getLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.getNameByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.getNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.getQNameByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.getQNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.getType

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.getValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.getValueByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.has_key

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesImpl.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesNSImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### xml.sax.expatreader.AttributesNSImpl.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesNSImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesNSImpl.getNameByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesNSImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesNSImpl.getQNameByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesNSImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesNSImpl.getQNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesNSImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.AttributesNSImpl.getValueByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.AttributesNSImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/xmlreader.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatLocator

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
    "xml.sax.xmlreader.Locator"
  ]
}

### xml.sax.expatreader.ExpatLocator.getColumnNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatLocator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatLocator.getLineNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatLocator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatLocator.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatLocator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatLocator.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatLocator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_close_source", 
    "_reset_cont_handler", 
    "_reset_lex_handler_prop", 
    "character_data", 
    "close", 
    "end_element", 
    "end_element_ns", 
    "end_namespace_decl", 
    "external_entity_ref", 
    "feed", 
    "getColumnNumber", 
    "getFeature", 
    "getLineNumber", 
    "getProperty", 
    "getPublicId", 
    "getSystemId", 
    "notation_decl", 
    "parse", 
    "prepareParser", 
    "processing_instruction", 
    "reset", 
    "setContentHandler", 
    "setFeature", 
    "setProperty", 
    "skipped_entity_handler", 
    "start_doctype_decl", 
    "start_element", 
    "start_element_ns", 
    "start_namespace_decl", 
    "unparsed_entity_decl"
  ], 
  "bases": [
    "xml.sax.xmlreader.IncrementalParser", 
    "xml.sax.xmlreader.Locator"
  ]
}

### xml.sax.expatreader.ExpatParser._close_source

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser._reset_cont_handler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser._reset_lex_handler_prop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.character_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.end_element

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.end_element_ns

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.end_namespace_decl

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.external_entity_ref

- Kind: method
- Signature: (self, context, base, sysid, pubid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "context", 
      "base", 
      "sysid", 
      "pubid"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.feed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "isFinal"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.getColumnNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.getFeature

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.getLineNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.getProperty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.notation_decl

- Kind: method
- Signature: (self, name, base, sysid, pubid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "base", 
      "sysid", 
      "pubid"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.parse

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.prepareParser

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.processing_instruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "target", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.setContentHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.setFeature

- Kind: method
- Signature: (self, name, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.setProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.skipped_entity_handler

- Kind: method
- Signature: (self, name, is_pe)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "is_pe"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.start_doctype_decl

- Kind: method
- Signature: (self, name, sysid, pubid, has_internal_subset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "sysid", 
      "pubid", 
      "has_internal_subset"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.start_element

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.start_element_ns

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.start_namespace_decl

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "uri"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.ExpatParser.unparsed_entity_decl

- Kind: method
- Signature: (self, name, base, sysid, pubid, notation_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.ExpatParser", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "name", 
      "base", 
      "sysid", 
      "pubid", 
      "notation_name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml.sax.expatreader.SAXException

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

### xml.sax.expatreader.SAXException.getException

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.SAXException", 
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

### xml.sax.expatreader.SAXException.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.SAXException", 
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

### xml.sax.expatreader.SAXNotRecognizedException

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

### xml.sax.expatreader.SAXNotSupportedException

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

### xml.sax.expatreader.SAXParseException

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

### xml.sax.expatreader.SAXParseException.getColumnNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.SAXParseException", 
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

### xml.sax.expatreader.SAXParseException.getLineNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.SAXParseException", 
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

### xml.sax.expatreader.SAXParseException.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.SAXParseException", 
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

### xml.sax.expatreader.SAXParseException.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax.expatreader.SAXParseException", 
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

### xml.sax.expatreader.SAXReaderNotAvailable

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

### xml.sax.expatreader._ClosedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### xml.sax.expatreader._mkproxy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

proxy(object[, callback]) -- create a proxy object that weakly
references 'object'.  'callback', if given, is called with a
reference to the proxy when 'object' is about to be finalized.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "proxy(object[, callback]) -- create a proxy object that weakly\nreferences 'object'.  'callback', if given, is called with a\nreference to the proxy when 'object' is about to be finalized.", 
    "kind": "native_callable"
  }
}

### xml.sax.expatreader.create_parser

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/xml/sax/expatreader.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### xml.sax.expatreader.feature_external_ges

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.expatreader.feature_external_pes

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.expatreader.feature_namespace_prefixes

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.expatreader.feature_namespaces

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.expatreader.feature_string_interning

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.expatreader.feature_validation

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.expatreader.property_interning_dict

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.expatreader.property_xml_string

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.sax.expatreader.version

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

- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.copy (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.get (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.getLength (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.getNameByQName (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.getNames (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.getQNameByName (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.getQNames (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.getType (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.getValue (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.getValueByQName (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.has_key (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.items (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.keys (Runtime class dictionary)
- xml.sax.expatreader.AttributesImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesImpl.values (Runtime class dictionary)
- xml.sax.expatreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesNSImpl.copy (Runtime class dictionary)
- xml.sax.expatreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesNSImpl.getNameByQName (Runtime class dictionary)
- xml.sax.expatreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesNSImpl.getQNameByName (Runtime class dictionary)
- xml.sax.expatreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesNSImpl.getQNames (Runtime class dictionary)
- xml.sax.expatreader.AttributesNSImpl — DECLARES_METHOD → xml.sax.expatreader.AttributesNSImpl.getValueByQName (Runtime class dictionary)
- xml.sax.expatreader.AttributesNSImpl — INHERITS → xml.sax.xmlreader.AttributesImpl (Runtime class __bases__)
- xml.sax.expatreader.ExpatLocator — DECLARES_METHOD → xml.sax.expatreader.ExpatLocator.getColumnNumber (Runtime class dictionary)
- xml.sax.expatreader.ExpatLocator — DECLARES_METHOD → xml.sax.expatreader.ExpatLocator.getLineNumber (Runtime class dictionary)
- xml.sax.expatreader.ExpatLocator — DECLARES_METHOD → xml.sax.expatreader.ExpatLocator.getPublicId (Runtime class dictionary)
- xml.sax.expatreader.ExpatLocator — DECLARES_METHOD → xml.sax.expatreader.ExpatLocator.getSystemId (Runtime class dictionary)
- xml.sax.expatreader.ExpatLocator — INHERITS → xml.sax.xmlreader.Locator (Runtime class __bases__)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser._close_source (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser._reset_cont_handler (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser._reset_lex_handler_prop (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.character_data (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.close (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.end_element (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.end_element_ns (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.end_namespace_decl (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.external_entity_ref (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.feed (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.getColumnNumber (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.getFeature (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.getLineNumber (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.getProperty (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.getPublicId (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.getSystemId (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.notation_decl (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.parse (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.prepareParser (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.processing_instruction (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.reset (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.setContentHandler (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.setFeature (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.setProperty (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.skipped_entity_handler (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.start_doctype_decl (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.start_element (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.start_element_ns (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.start_namespace_decl (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — DECLARES_METHOD → xml.sax.expatreader.ExpatParser.unparsed_entity_decl (Runtime class dictionary)
- xml.sax.expatreader.ExpatParser — INHERITS → xml.sax.xmlreader.IncrementalParser (Runtime class __bases__)
- xml.sax.expatreader.ExpatParser — INHERITS → xml.sax.xmlreader.Locator (Runtime class __bases__)
- xml.sax.expatreader.SAXException — DECLARES_METHOD → xml.sax.expatreader.SAXException.getException (Runtime class dictionary)
- xml.sax.expatreader.SAXException — DECLARES_METHOD → xml.sax.expatreader.SAXException.getMessage (Runtime class dictionary)
- xml.sax.expatreader.SAXException — INHERITS → exceptions.Exception (Runtime class __bases__)
- xml.sax.expatreader.SAXNotRecognizedException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.expatreader.SAXNotSupportedException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.expatreader.SAXParseException — DECLARES_METHOD → xml.sax.expatreader.SAXParseException.getColumnNumber (Runtime class dictionary)
- xml.sax.expatreader.SAXParseException — DECLARES_METHOD → xml.sax.expatreader.SAXParseException.getLineNumber (Runtime class dictionary)
- xml.sax.expatreader.SAXParseException — DECLARES_METHOD → xml.sax.expatreader.SAXParseException.getPublicId (Runtime class dictionary)
- xml.sax.expatreader.SAXParseException — DECLARES_METHOD → xml.sax.expatreader.SAXParseException.getSystemId (Runtime class dictionary)
- xml.sax.expatreader.SAXParseException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.expatreader.SAXReaderNotAvailable — INHERITS → xml.sax._exceptions.SAXNotSupportedException (Runtime class __bases__)
- xml.sax.expatreader — IMPORTS → xml.parsers.expat (Runtime module namespace reference)
- xml.sax.expatreader — IMPORTS → xml.sax.handler (Runtime module namespace reference)
- xml.sax.expatreader — IMPORTS → xml.sax.saxutils (Runtime module namespace reference)
- xml.sax.expatreader — IMPORTS → xml.sax.xmlreader (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:59Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 72 relationships.
