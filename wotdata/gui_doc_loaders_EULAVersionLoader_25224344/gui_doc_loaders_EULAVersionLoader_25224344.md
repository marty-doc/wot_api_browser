# gui.doc_loaders.EULAVersionLoader runtime API

- Module: gui.doc_loaders.EULAVersionLoader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:51Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.doc_loaders.EULAVersionLoader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EULAVersionLoader", 
    "ResMgr", 
    "SoftException", 
    "VERSION_FILE_PATH", 
    "VERSION_TAG", 
    "absolute_import"
  ]
}

### gui.doc_loaders.EULAVersionLoader.EULAVersionLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "loadXMLVersion", 
    "xmlVersion"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.EULAVersionLoader.EULAVersionLoader.loadXMLVersion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.EULAVersionLoader.EULAVersionLoader"
}

### gui.doc_loaders.EULAVersionLoader.EULAVersionLoader.xmlVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.EULAVersionLoader.EULAVersionLoader"
}

### gui.doc_loaders.EULAVersionLoader.SoftException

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

### gui.doc_loaders.EULAVersionLoader.VERSION_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.EULAVersionLoader.VERSION_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.doc_loaders.EULAVersionLoader.EULAVersionLoader — DECLARES_METHOD → gui.doc_loaders.EULAVersionLoader.EULAVersionLoader.loadXMLVersion (Runtime class dictionary)
- gui.doc_loaders.EULAVersionLoader.EULAVersionLoader — DECLARES_PROPERTY → gui.doc_loaders.EULAVersionLoader.EULAVersionLoader.xmlVersion (Runtime property descriptor)
- gui.doc_loaders.EULAVersionLoader.EULAVersionLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.EULAVersionLoader.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.doc_loaders.EULAVersionLoader — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:18Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.
