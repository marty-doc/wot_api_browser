# gui.customization.constants runtime API

- Module: gui.customization.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:50Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.customization.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "C11N_VIEW_IDS_THAT_SUSPEND_HIGHLIGHTER", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "R", 
    "absolute_import"
  ]
}

### gui.customization.constants.CustomizationModeSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BOTTOM_PANEL", 
    "CAROUSEL", 
    "CONTEXT_MENU", 
    "NOTIFICATION", 
    "PROPERTIES_SHEET", 
    "REWARD_WINDOW", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.constants.CustomizationModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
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

- gui.customization.constants.CustomizationModeSource — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.constants.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:11Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
