# gui.wgnc.xml.gui_parsers runtime API

- Module: gui.wgnc.xml.gui_parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:52Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.wgnc.xml.gui_parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GUIItemsParser_v2", 
    "LOG_WARNING", 
    "ParsersCollection", 
    "SectionParser", 
    "WGNC_POP_UP_PRIORITIES", 
    "_BrowserParser", 
    "_ButtonsParser", 
    "_GUIActionsParser", 
    "_GUIItemsParser", 
    "_PollParser", 
    "_PopUpParser", 
    "_WindowParser", 
    "formatText", 
    "gui_items"
  ]
}

### gui.wgnc.xml.gui_parsers.GUIItemsParser_v2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.wgnc.xml.gui_parsers._GUIItemsParser"
  ]
}

### gui.wgnc.xml.gui_parsers.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.xml.gui_parsers.ParsersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_parsers", 
    "clear", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.gui_parsers.ParsersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers.ParsersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers.ParsersCollection.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers.ParsersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers.SectionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_readString", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.xml.gui_parsers.SectionParser._readString

- Kind: method
- Signature: (self, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers.SectionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers.SectionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._BrowserParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.gui_parsers._BrowserParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._BrowserParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._BrowserParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._BrowserParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._ButtonsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.gui_parsers._ButtonsParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._ButtonsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._ButtonsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._ButtonsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._GUIActionsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.gui_parsers._GUIActionsParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIActionsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._GUIActionsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIActionsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._GUIItemsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.ParsersCollection"
  ]
}

### gui.wgnc.xml.gui_parsers._GUIItemsParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIItemsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._GUIItemsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIItemsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._PollParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.gui_parsers._WindowParser"
  ]
}

### gui.wgnc.xml.gui_parsers._PollParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._PollParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._PopUpParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.gui_parsers._PopUpParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._PopUpParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._PopUpParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._PopUpParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._WindowParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_itemClass", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.gui_parsers._WindowParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._WindowParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers._WindowParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._WindowParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/gui_parsers.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.gui_parsers.formatText

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/format_by_tags.py", 
    "first_line": 276, 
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

- gui.wgnc.xml.gui_parsers.GUIItemsParser_v2 — INHERITS → gui.wgnc.xml.gui_parsers._GUIItemsParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers.ParsersCollection — DECLARES_METHOD → gui.wgnc.xml.gui_parsers.ParsersCollection.clear (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.ParsersCollection — DECLARES_METHOD → gui.wgnc.xml.gui_parsers.ParsersCollection.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.ParsersCollection — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers.SectionParser._readString (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers.SectionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers.SectionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.SectionParser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._BrowserParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._BrowserParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._BrowserParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._BrowserParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._BrowserParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._ButtonsParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._ButtonsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._ButtonsParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._ButtonsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._ButtonsParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._GUIActionsParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._GUIActionsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._GUIActionsParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._GUIActionsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._GUIActionsParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._GUIItemsParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._GUIItemsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._GUIItemsParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._GUIItemsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._GUIItemsParser — INHERITS → gui.wgnc.xml.shared_parsers.ParsersCollection (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._PollParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._PollParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._PollParser — INHERITS → gui.wgnc.xml.gui_parsers._WindowParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._PopUpParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._PopUpParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._PopUpParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._PopUpParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._PopUpParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._WindowParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._WindowParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._WindowParser — DECLARES_METHOD → gui.wgnc.xml.gui_parsers._WindowParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._WindowParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers — IMPORTS → gui.wgnc.gui_items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:52Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 29 relationships.
