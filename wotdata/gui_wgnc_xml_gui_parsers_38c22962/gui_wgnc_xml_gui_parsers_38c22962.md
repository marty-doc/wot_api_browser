# gui.wgnc.xml.gui_parsers runtime API

- Module: gui.wgnc.xml.gui_parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:11Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.wgnc.xml.gui_parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 3, 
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
  "callable": true
}

### gui.wgnc.xml.gui_parsers.ParsersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers.ParsersCollection"
}

### gui.wgnc.xml.gui_parsers.ParsersCollection.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers.ParsersCollection"
}

### gui.wgnc.xml.gui_parsers.SectionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser"
}

### gui.wgnc.xml.gui_parsers.SectionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser"
}

### gui.wgnc.xml.gui_parsers.SectionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser"
}

### gui.wgnc.xml.gui_parsers._BrowserParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers._BrowserParser"
}

### gui.wgnc.xml.gui_parsers._BrowserParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._BrowserParser"
}

### gui.wgnc.xml.gui_parsers._ButtonsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers._ButtonsParser"
}

### gui.wgnc.xml.gui_parsers._ButtonsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._ButtonsParser"
}

### gui.wgnc.xml.gui_parsers._GUIActionsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIActionsParser"
}

### gui.wgnc.xml.gui_parsers._GUIActionsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIActionsParser"
}

### gui.wgnc.xml.gui_parsers._GUIItemsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIItemsParser"
}

### gui.wgnc.xml.gui_parsers._GUIItemsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIItemsParser"
}

### gui.wgnc.xml.gui_parsers._PollParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers._PollParser"
}

### gui.wgnc.xml.gui_parsers._PopUpParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers._PopUpParser"
}

### gui.wgnc.xml.gui_parsers._PopUpParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._PopUpParser"
}

### gui.wgnc.xml.gui_parsers._WindowParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.wgnc.xml.gui_parsers._WindowParser"
}

### gui.wgnc.xml.gui_parsers._WindowParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.gui_parsers._WindowParser"
}

### gui.wgnc.xml.gui_parsers.formatText

- Kind: function
- Signature: (text)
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

- 2026-12-13T12:31:11Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 29 relationships.
