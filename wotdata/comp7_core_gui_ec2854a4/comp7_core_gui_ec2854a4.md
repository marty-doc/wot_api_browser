# comp7_core.gui runtime API

- Module: comp7_core.gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:20Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### comp7_core.gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Scaleform", 
    "_initBattleCtrlIDs", 
    "absolute_import", 
    "battle_constants", 
    "battle_control", 
    "battle_results", 
    "comp7_core_constants", 
    "impl", 
    "ingame_help", 
    "initBattleCtrlIDs", 
    "initCoreGuiTypes"
  ]
}

### comp7_core.gui._initBattleCtrlIDs

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.initBattleCtrlIDs

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.initCoreGuiTypes

- Kind: function
- Signature: (personality)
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

- comp7_core.gui — IMPORTS → comp7_core.gui.Scaleform (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.battle_control (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.battle_results (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.comp7_core_constants (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.impl (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.ingame_help (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → gui.battle_control.battle_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:20Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 7 relationships.
