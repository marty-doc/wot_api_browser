# xml.parsers.expat runtime API

- Module: xml.parsers.expat
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:58Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### xml.parsers.expat

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EXPAT_VERSION", 
    "ErrorString", 
    "ExpatError", 
    "ParserCreate", 
    "XMLParserType", 
    "XML_PARAM_ENTITY_PARSING_ALWAYS", 
    "XML_PARAM_ENTITY_PARSING_NEVER", 
    "XML_PARAM_ENTITY_PARSING_UNLESS_STANDALONE", 
    "error", 
    "errors", 
    "expat_CAPI", 
    "features", 
    "model", 
    "native_encoding", 
    "version_info"
  ]
}

### xml.parsers.expat.EXPAT_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### xml.parsers.expat.ErrorString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ErrorString(errno) -> string
Returns string error for given number.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ErrorString(errno) -> string\nReturns string error for given number.", 
    "kind": "native_callable"
  }
}

### xml.parsers.expat.ExpatError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### xml.parsers.expat.ParserCreate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ParserCreate([encoding[, namespace_separator]]) -> parser
Return a new XML parser object.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ParserCreate([encoding[, namespace_separator]]) -> parser\nReturn a new XML parser object.", 
    "kind": "native_callable"
  }
}

### xml.parsers.expat.XMLParserType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

XML parser

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### xml.parsers.expat.XML_PARAM_ENTITY_PARSING_ALWAYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### xml.parsers.expat.XML_PARAM_ENTITY_PARSING_NEVER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### xml.parsers.expat.XML_PARAM_ENTITY_PARSING_UNLESS_STANDALONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### xml.parsers.expat.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### xml.parsers.expat.native_encoding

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

- xml.parsers.expat.ExpatError — INHERITS → exceptions.Exception (Runtime class __bases__)
- xml.parsers.expat.XMLParserType — INHERITS → __builtin__.object (Runtime class __bases__)
- xml.parsers.expat.error — INHERITS → exceptions.Exception (Runtime class __bases__)
- xml.parsers.expat — IMPORTS → pyexpat.errors (Runtime module namespace reference)
- xml.parsers.expat — IMPORTS → pyexpat.model (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:58Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 5 relationships.
