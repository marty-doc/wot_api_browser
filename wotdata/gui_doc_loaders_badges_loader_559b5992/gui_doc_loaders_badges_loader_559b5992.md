# gui.doc_loaders.badges_loader runtime API

- Module: gui.doc_loaders.badges_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:51Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.doc_loaders.badges_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 4, 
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
  "attribute_count": 4, 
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
  "attribute_count": 3, 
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
  "callable": true
}

### gui.doc_loaders.badges_loader.getAvailableBadges

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.badges_loader.getSelectedByLayout

- Kind: function
- Signature: (badgesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.badges_loader.reloadAvailableBadges

- Kind: function
- Signature: ()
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

- gui.doc_loaders.badges_loader.BadgeLayouts — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.doc_loaders.badges_loader.BadgeTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.doc_loaders.badges_loader.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.doc_loaders.badges_loader — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:17Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 4 relationships.
