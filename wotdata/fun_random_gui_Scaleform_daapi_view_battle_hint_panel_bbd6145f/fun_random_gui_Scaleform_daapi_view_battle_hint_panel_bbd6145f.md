# fun_random.gui.Scaleform.daapi.view.battle.hint_panel runtime API

- Module: fun_random.gui.Scaleform.daapi.view.battle.hint_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:12Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FunRandomBattleHintPanel", 
    "absolute_import", 
    "component", 
    "hint_panel_plugin", 
    "plugins"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel._createPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/battle/hint_panel/component.py", 
    "first_line": 9, 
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

- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel._createPlugins (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel — IMPORTS → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel — IMPORTS → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.hint_panel_plugin (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel — IMPORTS → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:12Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 5 relationships.
