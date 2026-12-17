# fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component runtime API

- Module: fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:12Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BattleHintPanel", 
    "FunRandomBattleHintPanel", 
    "absolute_import", 
    "plugins"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleHintPanel__gameplayLogic", 
    "_BattleHintPanel__getActiveHintData", 
    "_BattleHintPanel__invalidateBtnHint", 
    "_BattleHintPanel__makeHotKey", 
    "_BattleHintPanel__prepareAndShowHint", 
    "_createPlugins", 
    "_dispose", 
    "_finiPlugins", 
    "_initPlugins", 
    "_onPrebattleEnter", 
    "_populate", 
    "getActiveHint", 
    "onHideComplete", 
    "onPlaySound", 
    "removeBtnHint", 
    "setBtnHint", 
    "setPeriod"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleHintPanelMeta.BattleHintPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._BattleHintPanel__getActiveHintData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._BattleHintPanel__invalidateBtnHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRemoved"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._BattleHintPanel__makeHotKey

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._BattleHintPanel__prepareAndShowHint

- Kind: method
- Signature: (self, isRemoved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRemoved"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._createPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._finiPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._initPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._onPrebattleEnter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.getActiveHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.onHideComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.onPlaySound

- Kind: method
- Signature: (self, soundType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.removeBtnHint

- Kind: method
- Signature: (self, btnID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "btnID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.setBtnHint

- Kind: method
- Signature: (self, btnID, hintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "btnID", 
      "hintData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.FunRandomBattleHintPanel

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

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.FunRandomBattleHintPanel._createPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.FunRandomBattleHintPanel", 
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

- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._BattleHintPanel__getActiveHintData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._BattleHintPanel__invalidateBtnHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._BattleHintPanel__makeHotKey (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._BattleHintPanel__prepareAndShowHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._createPlugins (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._dispose (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._finiPlugins (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._initPlugins (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._onPrebattleEnter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel._populate (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.getActiveHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.onHideComplete (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.onPlaySound (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.removeBtnHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.setBtnHint (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel.setPeriod (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — INHERITS → gui.Scaleform.daapi.view.meta.BattleHintPanelMeta.BattleHintPanelMeta (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.BattleHintPanel — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.FunRandomBattleHintPanel — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.FunRandomBattleHintPanel._createPlugins (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component.FunRandomBattleHintPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component — IMPORTS → fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:12Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 21 relationships.
