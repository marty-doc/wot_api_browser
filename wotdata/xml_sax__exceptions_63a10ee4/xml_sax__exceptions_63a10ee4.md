# xml.sax._exceptions runtime API

- Module: xml.sax._exceptions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:58Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### xml.sax._exceptions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SAXException", 
    "SAXNotRecognizedException", 
    "SAXNotSupportedException", 
    "SAXParseException", 
    "SAXReaderNotAvailable"
  ]
}

### xml.sax._exceptions.SAXException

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

### xml.sax._exceptions.SAXException.getException

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax._exceptions.SAXException", 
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

### xml.sax._exceptions.SAXException.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax._exceptions.SAXException", 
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

### xml.sax._exceptions.SAXNotRecognizedException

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

### xml.sax._exceptions.SAXNotSupportedException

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

### xml.sax._exceptions.SAXParseException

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

### xml.sax._exceptions.SAXParseException.getColumnNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax._exceptions.SAXParseException", 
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

### xml.sax._exceptions.SAXParseException.getLineNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax._exceptions.SAXParseException", 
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

### xml.sax._exceptions.SAXParseException.getPublicId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax._exceptions.SAXParseException", 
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

### xml.sax._exceptions.SAXParseException.getSystemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml.sax._exceptions.SAXParseException", 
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

### xml.sax._exceptions.SAXReaderNotAvailable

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- xml.sax._exceptions.SAXException — DECLARES_METHOD → xml.sax._exceptions.SAXException.getException (Runtime class dictionary)
- xml.sax._exceptions.SAXException — DECLARES_METHOD → xml.sax._exceptions.SAXException.getMessage (Runtime class dictionary)
- xml.sax._exceptions.SAXException — INHERITS → exceptions.Exception (Runtime class __bases__)
- xml.sax._exceptions.SAXNotRecognizedException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax._exceptions.SAXNotSupportedException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax._exceptions.SAXParseException — DECLARES_METHOD → xml.sax._exceptions.SAXParseException.getColumnNumber (Runtime class dictionary)
- xml.sax._exceptions.SAXParseException — DECLARES_METHOD → xml.sax._exceptions.SAXParseException.getLineNumber (Runtime class dictionary)
- xml.sax._exceptions.SAXParseException — DECLARES_METHOD → xml.sax._exceptions.SAXParseException.getPublicId (Runtime class dictionary)
- xml.sax._exceptions.SAXParseException — DECLARES_METHOD → xml.sax._exceptions.SAXParseException.getSystemId (Runtime class dictionary)
- xml.sax._exceptions.SAXParseException — INHERITS → xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax._exceptions.SAXReaderNotAvailable — INHERITS → xml.sax._exceptions.SAXNotSupportedException (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:58Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
