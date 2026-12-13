# fun_random.gui.ingame_help runtime API

- Module: fun_random.gui.ingame_help
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:28Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### fun_random.gui.ingame_help

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HelpPagePriority", 
    "absolute_import", 
    "detailed_help_pages", 
    "fun_random_pages"
  ]
}

### fun_random.gui.ingame_help.HelpPagePriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM"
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

- fun_random.gui.ingame_help.HelpPagePriority — INHERITS → gui.ingame_help.detailed_help_pages.HelpPagePriority (Runtime class __bases__)
- fun_random.gui.ingame_help — IMPORTS → fun_random.gui.ingame_help.fun_random_pages (Runtime module namespace reference)
- fun_random.gui.ingame_help — IMPORTS → gui.ingame_help.detailed_help_pages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:28Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 3 relationships.
