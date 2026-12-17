# gui.wgnc.xml runtime API

- Module: gui.wgnc.xml
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:49Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.wgnc.xml

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ParseError", 
    "ResMgr", 
    "_NotificationParser", 
    "_PARSER_BY_VER", 
    "_parse", 
    "actions_parsers", 
    "format_by_tags", 
    "fromSection", 
    "fromString", 
    "gui_parsers", 
    "proxy_data_parsers", 
    "shared_parsers"
  ]
}

### gui.wgnc.xml.ParseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.wgnc.xml._NotificationParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_actionsParser", 
    "_guiParser", 
    "_proxyDataParser", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml._NotificationParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml._NotificationParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/__init__.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml._NotificationParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml._NotificationParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/__init__.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml._parse

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.fromSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/__init__.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.fromString

- Kind: function
- Signature: (xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xml"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/__init__.py", 
    "first_line": 79, 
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

- gui.wgnc.xml.ParseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.xml._NotificationParser — DECLARES_METHOD → gui.wgnc.xml._NotificationParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml._NotificationParser — DECLARES_METHOD → gui.wgnc.xml._NotificationParser.parse (Runtime class dictionary)
- gui.wgnc.xml._NotificationParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.wgnc.xml — IMPORTS → gui.wgnc.xml.actions_parsers (Runtime module namespace reference)
- gui.wgnc.xml — IMPORTS → gui.wgnc.xml.format_by_tags (Runtime module namespace reference)
- gui.wgnc.xml — IMPORTS → gui.wgnc.xml.gui_parsers (Runtime module namespace reference)
- gui.wgnc.xml — IMPORTS → gui.wgnc.xml.proxy_data_parsers (Runtime module namespace reference)
- gui.wgnc.xml — IMPORTS → gui.wgnc.xml.shared_parsers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:49Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 10 relationships.
