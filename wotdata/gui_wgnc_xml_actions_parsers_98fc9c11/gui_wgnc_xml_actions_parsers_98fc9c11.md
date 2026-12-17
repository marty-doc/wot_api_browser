# gui.wgnc.xml.actions_parsers runtime API

- Module: gui.wgnc.xml.actions_parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:50Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.wgnc.xml.actions_parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ActionsParser_v2", 
    "ParseError", 
    "ParsersCollection", 
    "SectionParser", 
    "_ActionsParser", 
    "_BrowseActionParser", 
    "_CallbackActionParser", 
    "_CustomActionsParser", 
    "_OpenWindowParser", 
    "_ReplaceButtonsAction", 
    "actions", 
    "parseSize", 
    "resource_helper", 
    "typing"
  ]
}

### gui.wgnc.xml.actions_parsers.ActionsParser_v2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.wgnc.xml.actions_parsers._ActionsParser"
  ]
}

### gui.wgnc.xml.actions_parsers.ParseError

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

### gui.wgnc.xml.actions_parsers.ParsersCollection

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

### gui.wgnc.xml.actions_parsers.ParsersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers.ParsersCollection", 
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

### gui.wgnc.xml.actions_parsers.ParsersCollection.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers.ParsersCollection", 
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

### gui.wgnc.xml.actions_parsers.SectionParser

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

### gui.wgnc.xml.actions_parsers.SectionParser._readString

- Kind: method
- Signature: (self, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers.SectionParser", 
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

### gui.wgnc.xml.actions_parsers.SectionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers.SectionParser", 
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

### gui.wgnc.xml.actions_parsers.SectionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers.SectionParser", 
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

### gui.wgnc.xml.actions_parsers._ActionsParser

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

### gui.wgnc.xml.actions_parsers._ActionsParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._ActionsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._ActionsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._ActionsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._BrowseActionParser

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

### gui.wgnc.xml.actions_parsers._BrowseActionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._BrowseActionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._BrowseActionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._BrowseActionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._CallbackActionParser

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

### gui.wgnc.xml.actions_parsers._CallbackActionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._CallbackActionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._CallbackActionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._CallbackActionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._CustomActionsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CustomActionsParser__getKeyName", 
    "_CustomActionsParser__parse", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.actions_parsers._CustomActionsParser._CustomActionsParser__getKeyName

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._CustomActionsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._CustomActionsParser._CustomActionsParser__parse

- Kind: method
- Signature: (self, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._CustomActionsParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._CustomActionsParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._CustomActionsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._CustomActionsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._CustomActionsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._OpenWindowParser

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

### gui.wgnc.xml.actions_parsers._OpenWindowParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._OpenWindowParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._OpenWindowParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._OpenWindowParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._ReplaceButtonsAction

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

### gui.wgnc.xml.actions_parsers._ReplaceButtonsAction.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._ReplaceButtonsAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers._ReplaceButtonsAction.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.actions_parsers._ReplaceButtonsAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/actions_parsers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.actions_parsers.parseSize

- Kind: function
- Signature: (sizeStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sizeStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/wgnc_helpers.py", 
    "first_line": 4, 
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

- gui.wgnc.xml.actions_parsers.ActionsParser_v2 — INHERITS → gui.wgnc.xml.actions_parsers._ActionsParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers.ParseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers.ParsersCollection — DECLARES_METHOD → gui.wgnc.xml.actions_parsers.ParsersCollection.clear (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.ParsersCollection — DECLARES_METHOD → gui.wgnc.xml.actions_parsers.ParsersCollection.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.ParsersCollection — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers.SectionParser._readString (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers.SectionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers.SectionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.SectionParser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._ActionsParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._ActionsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._ActionsParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._ActionsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._ActionsParser — INHERITS → gui.wgnc.xml.shared_parsers.ParsersCollection (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._BrowseActionParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._BrowseActionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._BrowseActionParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._BrowseActionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._BrowseActionParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._CallbackActionParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._CallbackActionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CallbackActionParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._CallbackActionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CallbackActionParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._CustomActionsParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._CustomActionsParser._CustomActionsParser__getKeyName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CustomActionsParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._CustomActionsParser._CustomActionsParser__parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CustomActionsParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._CustomActionsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CustomActionsParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._CustomActionsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CustomActionsParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._OpenWindowParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._OpenWindowParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._OpenWindowParser — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._OpenWindowParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._OpenWindowParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._ReplaceButtonsAction — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._ReplaceButtonsAction.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._ReplaceButtonsAction — DECLARES_METHOD → gui.wgnc.xml.actions_parsers._ReplaceButtonsAction.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._ReplaceButtonsAction — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers — IMPORTS → gui.wgnc.actions (Runtime module namespace reference)
- gui.wgnc.xml.actions_parsers — IMPORTS → resource_helper (Runtime module namespace reference)
- gui.wgnc.xml.actions_parsers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:50Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 32 relationships.
