# gui.doc_loaders runtime API

- Module: gui.doc_loaders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:57Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gui.doc_loaders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "EULAVersionLoader", 
    "GuiColorsLoader", 
    "GuiDirReader", 
    "GuiSoundsLoader", 
    "WindowsStoredDataLoader", 
    "_xml", 
    "absolute_import", 
    "badges_loader", 
    "battle_royale_settings_loader", 
    "blur_loader", 
    "hints_layout", 
    "manual_xml_data_reader", 
    "messages_panel_reader", 
    "prebattle_tips_loader", 
    "readDict", 
    "surveys_loader"
  ]
}

### gui.doc_loaders.readDict

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "converter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/doc_loaders/__init__.py", 
    "first_line": 16, 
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

- gui.doc_loaders — IMPORTS → gui.doc_loaders.EULAVersionLoader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.GuiDirReader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.GuiSoundsLoader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.WindowsStoredDataLoader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.badges_loader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.battle_royale_settings_loader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.blur_loader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.hints_layout (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.manual_xml_data_reader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.messages_panel_reader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.prebattle_tips_loader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → gui.doc_loaders.surveys_loader (Runtime module namespace reference)
- gui.doc_loaders — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:57Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 14 relationships.
