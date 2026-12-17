# pyexpat runtime API

- Module: pyexpat
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:38Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### pyexpat

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Python wrapper for Expat parser.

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

### pyexpat.EXPAT_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pyexpat.ErrorString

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

### pyexpat.ExpatError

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

### pyexpat.ParserCreate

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

### pyexpat.XMLParserType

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

### pyexpat.XML_PARAM_ENTITY_PARSING_ALWAYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### pyexpat.XML_PARAM_ENTITY_PARSING_NEVER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### pyexpat.XML_PARAM_ENTITY_PARSING_UNLESS_STANDALONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### pyexpat.error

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

### pyexpat.native_encoding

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

- pyexpat.ExpatError — INHERITS → exceptions.Exception (Runtime class __bases__)
- pyexpat.XMLParserType — INHERITS → __builtin__.object (Runtime class __bases__)
- pyexpat.error — INHERITS → exceptions.Exception (Runtime class __bases__)
- pyexpat — IMPORTS → pyexpat.errors (Runtime module namespace reference)
- pyexpat — IMPORTS → pyexpat.model (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:38Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 5 relationships.
