# gui.doc_loaders.GuiDirReader runtime API

- Module: gui.doc_loaders.GuiDirReader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:51Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.doc_loaders.GuiDirReader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CURRENT_REALM", 
    "GuiDirReader", 
    "ResMgr", 
    "absolute_import"
  ]
}

### gui.doc_loaders.GuiDirReader.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.GuiDirReader.GuiDirReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "SCALEFORM_STARTUP_VIDEO_MASK", 
    "SCALEFORM_STARTUP_VIDEO_PATH", 
    "VIDEO_EXTENSION", 
    "computeVideoParams", 
    "getAvailableIntroVideoFiles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.GuiDirReader.GuiDirReader.computeVideoParams

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiDirReader.GuiDirReader"
}

### gui.doc_loaders.GuiDirReader.GuiDirReader.getAvailableIntroVideoFiles

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiDirReader.GuiDirReader"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.doc_loaders.GuiDirReader.GuiDirReader — DECLARES_METHOD → gui.doc_loaders.GuiDirReader.GuiDirReader.computeVideoParams (Runtime class dictionary)
- gui.doc_loaders.GuiDirReader.GuiDirReader — DECLARES_METHOD → gui.doc_loaders.GuiDirReader.GuiDirReader.getAvailableIntroVideoFiles (Runtime class dictionary)
- gui.doc_loaders.GuiDirReader.GuiDirReader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.GuiDirReader — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:18Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
