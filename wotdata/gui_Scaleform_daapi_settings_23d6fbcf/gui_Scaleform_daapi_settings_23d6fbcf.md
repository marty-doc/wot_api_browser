# gui.Scaleform.daapi.settings runtime API

- Module: gui.Scaleform.daapi.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:11Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BUTTON_LINKAGES", 
    "absolute_import", 
    "config", 
    "views"
  ]
}

### gui.Scaleform.daapi.settings.BUTTON_LINKAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BUTTON_BLACK", 
    "BUTTON_LINK", 
    "BUTTON_NORMAL", 
    "BUTTON_RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.settings.BUTTON_LINKAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.settings — IMPORTS → gui.Scaleform.daapi.settings.config (Runtime module namespace reference)
- gui.Scaleform.daapi.settings — IMPORTS → gui.Scaleform.daapi.settings.views (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:11Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 3 relationships.
