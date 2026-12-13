# dossiers2.ui runtime API

- Module: dossiers2.ui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:16Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### dossiers2.ui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "absolute_import", 
    "achievements", 
    "achieves_init", 
    "init", 
    "layouts", 
    "ui_layouts_init"
  ]
}

### dossiers2.ui.achieves_init

- Kind: function
- Signature: (achievesMappingXmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.ui.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.ui.ui_layouts_init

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

- dossiers2.ui — IMPORTS → dossiers2.ui.achievements (Runtime module namespace reference)
- dossiers2.ui — IMPORTS → dossiers2.ui.layouts (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:16Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
