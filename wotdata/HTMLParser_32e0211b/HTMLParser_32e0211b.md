# HTMLParser runtime API

- Module: HTMLParser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:21Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### HTMLParser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "HTMLParseError", 
    "HTMLParser", 
    "attrfind", 
    "charref", 
    "commentclose", 
    "endendtag", 
    "endtagfind", 
    "entityref", 
    "incomplete", 
    "interesting_normal", 
    "locatestarttagend", 
    "markupbase", 
    "piclose", 
    "re", 
    "starttagopen", 
    "tagfind", 
    "tagfind_tolerant"
  ]
}

### HTMLParser.HTMLParseError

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

### HTMLParser.HTMLParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CDATA_CONTENT_ELEMENTS", 
    "_HTMLParser__starttag_text", 
    "check_for_whole_start_tag", 
    "clear_cdata_mode", 
    "close", 
    "entitydefs", 
    "error", 
    "feed", 
    "get_starttag_text", 
    "goahead", 
    "handle_charref", 
    "handle_comment", 
    "handle_data", 
    "handle_decl", 
    "handle_endtag", 
    "handle_entityref", 
    "handle_pi", 
    "handle_startendtag", 
    "handle_starttag", 
    "parse_bogus_comment", 
    "parse_endtag", 
    "parse_html_declaration", 
    "parse_pi", 
    "parse_starttag", 
    "reset", 
    "set_cdata_mode", 
    "unescape", 
    "unknown_decl"
  ], 
  "bases": [
    "markupbase.ParserBase"
  ]
}

### HTMLParser.HTMLParser.check_for_whole_start_tag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.clear_cdata_mode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.error

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.feed

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.get_starttag_text

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.goahead

- Kind: method
- Signature: (self, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_charref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_comment

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_decl

- Kind: method
- Signature: (self, decl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_entityref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_pi

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_startendtag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.handle_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.parse_bogus_comment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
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
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.parse_endtag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.parse_html_declaration

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.parse_pi

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.parse_starttag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.set_cdata_mode

- Kind: method
- Signature: (self, elem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "elem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.unescape

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HTMLParser.HTMLParser.unknown_decl

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HTMLParser.HTMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/HTMLParser.py", 
    "first_line": 442, 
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

- HTMLParser.HTMLParseError — INHERITS → exceptions.Exception (Runtime class __bases__)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.check_for_whole_start_tag (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.clear_cdata_mode (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.close (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.error (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.feed (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.get_starttag_text (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.goahead (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_charref (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_comment (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_data (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_decl (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_endtag (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_entityref (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_pi (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_startendtag (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.handle_starttag (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.parse_bogus_comment (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.parse_endtag (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.parse_html_declaration (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.parse_pi (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.parse_starttag (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.reset (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.set_cdata_mode (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.unescape (Runtime class dictionary)
- HTMLParser.HTMLParser — DECLARES_METHOD → HTMLParser.HTMLParser.unknown_decl (Runtime class dictionary)
- HTMLParser.HTMLParser — INHERITS → markupbase.ParserBase (Runtime class __bases__)
- HTMLParser — IMPORTS → markupbase (Runtime module namespace reference)
- HTMLParser — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:21Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 29 relationships.
