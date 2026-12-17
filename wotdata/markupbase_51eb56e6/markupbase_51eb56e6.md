# markupbase runtime API

- Module: markupbase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:44Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### markupbase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ParserBase", 
    "_commentclose", 
    "_declname_match", 
    "_declstringlit_match", 
    "_markedsectionclose", 
    "_msmarkedsectionclose"
  ]
}

### markupbase.ParserBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_decl_otherchars", 
    "_parse_doctype_attlist", 
    "_parse_doctype_element", 
    "_parse_doctype_entity", 
    "_parse_doctype_notation", 
    "_parse_doctype_subset", 
    "_scan_name", 
    "error", 
    "getpos", 
    "parse_comment", 
    "parse_declaration", 
    "parse_marked_section", 
    "reset", 
    "unknown_decl", 
    "updatepos"
  ], 
  "bases": []
}

### markupbase.ParserBase._parse_doctype_attlist

- Kind: method
- Signature: (self, i, declstartpos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "declstartpos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase._parse_doctype_element

- Kind: method
- Signature: (self, i, declstartpos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "declstartpos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase._parse_doctype_entity

- Kind: method
- Signature: (self, i, declstartpos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "declstartpos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase._parse_doctype_notation

- Kind: method
- Signature: (self, i, declstartpos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "declstartpos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase._parse_doctype_subset

- Kind: method
- Signature: (self, i, declstartpos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "declstartpos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase._scan_name

- Kind: method
- Signature: (self, i, declstartpos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "declstartpos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase.error

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase.getpos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase.parse_comment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "report"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase.parse_declaration

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase.parse_marked_section

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "report"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase.unknown_decl

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase.ParserBase.updatepos

- Kind: method
- Signature: (self, i, j)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "markupbase.ParserBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "j"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/markupbase.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### markupbase._declname_match

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

### markupbase._declstringlit_match

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase._parse_doctype_attlist (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase._parse_doctype_element (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase._parse_doctype_entity (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase._parse_doctype_notation (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase._parse_doctype_subset (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase._scan_name (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase.error (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase.getpos (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase.parse_comment (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase.parse_declaration (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase.parse_marked_section (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase.reset (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase.unknown_decl (Runtime class dictionary)
- markupbase.ParserBase — DECLARES_METHOD → markupbase.ParserBase.updatepos (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:44Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 14 relationships.
