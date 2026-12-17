# frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:03Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FrontlinePlatoonPanelMeta", 
    "PlayersPanel"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setMaxDisplayedInviteMessagesS", 
    "as_setPlatoonTitleS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta.as_setMaxDisplayedInviteMessagesS

- Kind: method
- Signature: (self, maxInvites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxInvites"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlinePlatoonPanelMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta.as_setPlatoonTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlinePlatoonPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_PlayersPanel__onBattleCommunicationSettingsChanged", 
    "_PlayersPanel__onSettingsChanged", 
    "_PlayersPanel__setMode", 
    "_dispose", 
    "_handleNextMode", 
    "_handleShowExtendedInfo", 
    "_populate", 
    "battleCommunications", 
    "guiSessionProvider", 
    "setInitialMode", 
    "setLargeMode", 
    "settingsCore", 
    "switchToOtherPlayer", 
    "tryToSetPanelModeByMouse", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.Scaleform.daapi.view.meta.PlayersPanelMeta.PlayersPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._PlayersPanel__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._PlayersPanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._PlayersPanel__setMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._handleNextMode

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.setInitialMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.setLargeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.switchToOtherPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.tryToSetPanelModeByMouse

- Kind: method
- Signature: (self, panelMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "panelMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "maxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 65, 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta.as_setMaxDisplayedInviteMessagesS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta.as_setPlatoonTitleS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.FrontlinePlatoonPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._PlayersPanel__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._PlayersPanel__onSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._PlayersPanel__setMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._handleNextMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._handleShowExtendedInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.setInitialMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.setLargeMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.switchToOtherPlayer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.tryToSetPanelModeByMouse (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel.updateVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — INHERITS → gui.Scaleform.daapi.view.meta.PlayersPanelMeta.PlayersPanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta.PlayersPanel — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:03Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.
