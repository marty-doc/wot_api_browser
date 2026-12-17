# comp7_core.gui runtime API

- Module: comp7_core.gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:25Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### comp7_core.gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.initBattleCtrlIDs

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.initCoreGuiTypes

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/__init__.py", 
    "first_line": 17, 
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

- comp7_core.gui — IMPORTS → comp7_core.gui.Scaleform (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.battle_control (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.battle_results (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.comp7_core_constants (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.impl (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → comp7_core.gui.ingame_help (Runtime module namespace reference)
- comp7_core.gui — IMPORTS → gui.battle_control.battle_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:25Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 7 relationships.
