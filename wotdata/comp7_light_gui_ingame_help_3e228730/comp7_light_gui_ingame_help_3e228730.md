# comp7_light.gui.ingame_help runtime API

- Module: comp7_light.gui.ingame_help
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:47Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### comp7_light.gui.ingame_help

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HelpPagePriority", 
    "absolute_import", 
    "detailed_help_pages"
  ]
}

### comp7_light.gui.ingame_help.HelpPagePriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_LIGHT"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.HelpPagePriority"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.ingame_help.HelpPagePriority — INHERITS → gui.ingame_help.detailed_help_pages.HelpPagePriority (Runtime class __bases__)
- comp7_light.gui.ingame_help — IMPORTS → comp7_light.gui.ingame_help.detailed_help_pages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:47Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
