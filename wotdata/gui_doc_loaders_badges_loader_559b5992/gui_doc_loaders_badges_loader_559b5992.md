# gui.doc_loaders.badges_loader runtime API

- Module: gui.doc_loaders.badges_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:58Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.doc_loaders.badges_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BadgeLayouts", 
    "BadgeTypes", 
    "CURRENT_REALM", 
    "ITEM_DEFS_PATH", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_BADGES_XML_PATH", 
    "_badges", 
    "_readBadges", 
    "absolute_import", 
    "getAvailableBadges", 
    "getSelectedByLayout", 
    "reloadAvailableBadges", 
    "resource_helper"
  ]
}

### gui.doc_loaders.badges_loader.BadgeLayouts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PREFIX", 
    "SUFFIX"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.doc_loaders.badges_loader.BadgeTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COLLAPSIBLE", 
    "OBSOLETE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.doc_loaders.badges_loader.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.badges_loader.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.badges_loader.SoftException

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

### gui.doc_loaders.badges_loader.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.doc_loaders.badges_loader._BADGES_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.badges_loader._readBadges

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/badges_loader.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.badges_loader.getAvailableBadges

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/badges_loader.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.badges_loader.getSelectedByLayout

- Kind: function
- Signature: (badgesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "badgesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/badges_loader.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.badges_loader.reloadAvailableBadges

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/badges_loader.py", 
    "first_line": 94, 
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

- gui.doc_loaders.badges_loader.BadgeLayouts — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.doc_loaders.badges_loader.BadgeTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.doc_loaders.badges_loader.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.doc_loaders.badges_loader — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:58Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 4 relationships.
