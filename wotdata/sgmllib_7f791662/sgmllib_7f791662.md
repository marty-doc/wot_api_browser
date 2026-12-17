# sgmllib runtime API

- Module: sgmllib
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:15Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### sgmllib

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "SGMLParseError", 
    "SGMLParser", 
    "TestSGMLParser", 
    "attrfind", 
    "charref", 
    "endbracket", 
    "entityref", 
    "incomplete", 
    "interesting", 
    "markupbase", 
    "piclose", 
    "re", 
    "shorttag", 
    "shorttagopen", 
    "starttagopen", 
    "tagfind", 
    "test"
  ]
}

### sgmllib.SGMLParseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.RuntimeError"
  ]
}

### sgmllib.SGMLParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_convert_ref", 
    "_decl_otherchars", 
    "close", 
    "convert_charref", 
    "convert_codepoint", 
    "convert_entityref", 
    "entity_or_charref", 
    "entitydefs", 
    "error", 
    "feed", 
    "finish_endtag", 
    "finish_shorttag", 
    "finish_starttag", 
    "get_starttag_text", 
    "goahead", 
    "handle_charref", 
    "handle_comment", 
    "handle_data", 
    "handle_decl", 
    "handle_endtag", 
    "handle_entityref", 
    "handle_pi", 
    "handle_starttag", 
    "parse_endtag", 
    "parse_pi", 
    "parse_starttag", 
    "report_unbalanced", 
    "reset", 
    "setliteral", 
    "setnomoretags", 
    "unknown_charref", 
    "unknown_endtag", 
    "unknown_entityref", 
    "unknown_starttag"
  ], 
  "bases": [
    "markupbase.ParserBase"
  ]
}

### sgmllib.SGMLParser._convert_ref

- Kind: method
- Signature: (self, match)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "match"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.convert_charref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.convert_codepoint

- Kind: method
- Signature: (self, codepoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "codepoint"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.convert_entityref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.error

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.feed

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.finish_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.finish_shorttag

- Kind: method
- Signature: (self, tag, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.finish_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.get_starttag_text

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.goahead

- Kind: method
- Signature: (self, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.handle_charref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.handle_comment

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.handle_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.handle_decl

- Kind: method
- Signature: (self, decl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.handle_endtag

- Kind: method
- Signature: (self, tag, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.handle_entityref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.handle_pi

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.handle_starttag

- Kind: method
- Signature: (self, tag, method, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tag", 
      "method", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.parse_endtag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.parse_pi

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.parse_starttag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.report_unbalanced

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.setliteral

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.setnomoretags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.unknown_charref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ref"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.unknown_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.unknown_entityref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ref"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.SGMLParser.unknown_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "close", 
    "flush", 
    "handle_comment", 
    "handle_data", 
    "unknown_charref", 
    "unknown_decl", 
    "unknown_endtag", 
    "unknown_entityref", 
    "unknown_starttag"
  ], 
  "bases": [
    "sgmllib.SGMLParser"
  ]
}

### sgmllib.TestSGMLParser.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser.handle_comment

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser.handle_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser.unknown_charref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ref"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser.unknown_decl

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser.unknown_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser.unknown_entityref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ref"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.TestSGMLParser.unknown_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sgmllib.test

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 516, 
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

- sgmllib.SGMLParseError — INHERITS → exceptions.RuntimeError (Runtime class __bases__)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser._convert_ref (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.close (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.convert_charref (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.convert_codepoint (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.convert_entityref (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.error (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.feed (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.finish_endtag (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.finish_shorttag (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.finish_starttag (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.get_starttag_text (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.goahead (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.handle_charref (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.handle_comment (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.handle_data (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.handle_decl (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.handle_endtag (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.handle_entityref (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.handle_pi (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.handle_starttag (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.parse_endtag (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.parse_pi (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.parse_starttag (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.report_unbalanced (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.reset (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.setliteral (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.setnomoretags (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.unknown_charref (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.unknown_endtag (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.unknown_entityref (Runtime class dictionary)
- sgmllib.SGMLParser — DECLARES_METHOD → sgmllib.SGMLParser.unknown_starttag (Runtime class dictionary)
- sgmllib.SGMLParser — INHERITS → markupbase.ParserBase (Runtime class __bases__)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.close (Runtime class dictionary)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.flush (Runtime class dictionary)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.handle_comment (Runtime class dictionary)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.handle_data (Runtime class dictionary)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.unknown_charref (Runtime class dictionary)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.unknown_decl (Runtime class dictionary)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.unknown_endtag (Runtime class dictionary)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.unknown_entityref (Runtime class dictionary)
- sgmllib.TestSGMLParser — DECLARES_METHOD → sgmllib.TestSGMLParser.unknown_starttag (Runtime class dictionary)
- sgmllib.TestSGMLParser — INHERITS → sgmllib.SGMLParser (Runtime class __bases__)
- sgmllib — IMPORTS → markupbase (Runtime module namespace reference)
- sgmllib — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:15Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 45 relationships.
