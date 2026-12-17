# gui.doc_loaders.GuiDirReader runtime API

- Module: gui.doc_loaders.GuiDirReader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:00Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.doc_loaders.GuiDirReader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 5, 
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
  "owner_class": "gui.doc_loaders.GuiDirReader.GuiDirReader", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiDirReader.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.GuiDirReader.GuiDirReader.getAvailableIntroVideoFiles

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.GuiDirReader.GuiDirReader", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiDirReader.py", 
    "first_line": 31, 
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

- gui.doc_loaders.GuiDirReader.GuiDirReader — DECLARES_METHOD → gui.doc_loaders.GuiDirReader.GuiDirReader.computeVideoParams (Runtime class dictionary)
- gui.doc_loaders.GuiDirReader.GuiDirReader — DECLARES_METHOD → gui.doc_loaders.GuiDirReader.GuiDirReader.getAvailableIntroVideoFiles (Runtime class dictionary)
- gui.doc_loaders.GuiDirReader.GuiDirReader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.GuiDirReader — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:00Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
