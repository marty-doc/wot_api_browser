# sgmllib runtime API

- Module: sgmllib
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:54Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### sgmllib

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "attribute_count": 3, 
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
  "attribute_count": 37, 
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
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.convert_charref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.convert_codepoint

- Kind: method
- Signature: (self, codepoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.convert_entityref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.error

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.feed

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.finish_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.finish_shorttag

- Kind: method
- Signature: (self, tag, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.finish_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.get_starttag_text

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.goahead

- Kind: method
- Signature: (self, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.handle_charref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.handle_comment

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.handle_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.handle_decl

- Kind: method
- Signature: (self, decl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.handle_endtag

- Kind: method
- Signature: (self, tag, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.handle_entityref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.handle_pi

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.handle_starttag

- Kind: method
- Signature: (self, tag, method, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.parse_endtag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.parse_pi

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.parse_starttag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.report_unbalanced

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.setliteral

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.setnomoretags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.unknown_charref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.unknown_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.unknown_entityref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.SGMLParser.unknown_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.SGMLParser"
}

### sgmllib.TestSGMLParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.TestSGMLParser.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.TestSGMLParser.handle_comment

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.TestSGMLParser.handle_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.TestSGMLParser.unknown_charref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.TestSGMLParser.unknown_decl

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.TestSGMLParser.unknown_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.TestSGMLParser.unknown_entityref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.TestSGMLParser.unknown_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "sgmllib.TestSGMLParser"
}

### sgmllib.test

- Kind: function
- Signature: (args=)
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

- 2026-12-13T12:35:54Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 45 relationships.
