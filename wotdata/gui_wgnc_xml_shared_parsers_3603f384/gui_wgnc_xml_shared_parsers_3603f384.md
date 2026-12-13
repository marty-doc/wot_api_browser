# gui.wgnc.xml.shared_parsers runtime API

- Module: gui.wgnc.xml.shared_parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:12Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.wgnc.xml.shared_parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "LOG_WARNING", 
    "ParseError", 
    "ParsersCollection", 
    "SectionParser"
  ]
}

### gui.wgnc.xml.shared_parsers.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.xml.shared_parsers.ParseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.wgnc.xml.shared_parsers.ParsersCollection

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

### gui.wgnc.xml.shared_parsers.ParsersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.shared_parsers.ParsersCollection"
}

### gui.wgnc.xml.shared_parsers.ParsersCollection.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.shared_parsers.ParsersCollection"
}

### gui.wgnc.xml.shared_parsers.SectionParser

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

### gui.wgnc.xml.shared_parsers.SectionParser._readString

- Kind: method
- Signature: (self, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.shared_parsers.SectionParser"
}

### gui.wgnc.xml.shared_parsers.SectionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.shared_parsers.SectionParser"
}

### gui.wgnc.xml.shared_parsers.SectionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.shared_parsers.SectionParser"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgnc.xml.shared_parsers.ParseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.xml.shared_parsers.ParsersCollection — DECLARES_METHOD → gui.wgnc.xml.shared_parsers.ParsersCollection.clear (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.ParsersCollection — DECLARES_METHOD → gui.wgnc.xml.shared_parsers.ParsersCollection.parse (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.ParsersCollection — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.shared_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.shared_parsers.SectionParser._readString (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.shared_parsers.SectionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.shared_parsers.SectionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.SectionParser — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:12Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
