# gui.Scaleform.daapi.view.battle.shared.hint_panel runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.hint_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:56Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.hint_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BattleHintPanel", 
    "absolute_import", 
    "component", 
    "dyn_squad_hint_plugin", 
    "hint_panel_plugin", 
    "plugins"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._BattleHintPanel__getActiveHintData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._BattleHintPanel__invalidateBtnHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._BattleHintPanel__makeHotKey

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._BattleHintPanel__prepareAndShowHint

- Kind: method
- Signature: (self, isRemoved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._createPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._finiPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._initPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._onPrebattleEnter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.getActiveHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.onHideComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.onPlaySound

- Kind: method
- Signature: (self, soundType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.removeBtnHint

- Kind: method
- Signature: (self, btnID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.setBtnHint

- Kind: method
- Signature: (self, btnID, hintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._BattleHintPanel__getActiveHintData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._BattleHintPanel__invalidateBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._BattleHintPanel__makeHotKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._BattleHintPanel__prepareAndShowHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._createPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._finiPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._initPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._onPrebattleEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.getActiveHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.onHideComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.onPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.removeBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.setBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — INHERITS → gui.Scaleform.daapi.view.meta.BattleHintPanelMeta.BattleHintPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.BattleHintPanel — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.hint_panel.component (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.hint_panel.dyn_squad_hint_plugin (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:56Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 22 relationships.
