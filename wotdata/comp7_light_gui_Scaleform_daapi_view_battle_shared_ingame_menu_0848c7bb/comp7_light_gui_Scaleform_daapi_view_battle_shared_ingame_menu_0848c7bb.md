# comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu runtime API

- Module: comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:27Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Comp7LightIngameMenu", 
    "IngameMenu", 
    "absolute_import", 
    "showComp7LightLeaverAliveWindow"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.Comp7LightIngameMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_showLeaverAliveWindow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.Comp7LightIngameMenu._showLeaverAliveWindow

- Kind: method
- Signature: (isPlayerIGR)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.Comp7LightIngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPlayerIGR"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_IngameMenu__doLeaveTutorial", 
    "_IngameMenu__isPlayerIGR", 
    "_IngameMenu__onViewLoaded", 
    "_IngameMenu__updateNewSettingsCount", 
    "_dispose", 
    "_doExit", 
    "_doLeaveArena", 
    "_getExitResult", 
    "_populate", 
    "_setMenuButtons", 
    "_setMenuButtonsLabels", 
    "_setServerSettings", 
    "_setServerStats", 
    "_showLeaverAliveWindow", 
    "cancelClick", 
    "connectionMgr", 
    "handleEscKey", 
    "helpClick", 
    "onCounterNeedUpdate", 
    "onWindowClose", 
    "quitBattleClick", 
    "serverStats", 
    "sessionProvider", 
    "settingsClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__doLeaveTutorial

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__isPlayerIGR

- Kind: method
- Signature: (playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__updateNewSettingsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._doExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._doLeaveArena

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setMenuButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setMenuButtonsLabels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._showLeaverAliveWindow

- Kind: method
- Signature: (isPlayerIGR)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPlayerIGR"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.cancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.helpClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.onCounterNeedUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.quitBattleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.settingsClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.showComp7LightLeaverAliveWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.Comp7LightIngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.Comp7LightIngameMenu._showLeaverAliveWindow (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.Comp7LightIngameMenu — INHERITS → gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__doLeaveTutorial (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__isPlayerIGR (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__onViewLoaded (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__updateNewSettingsCount (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._dispose (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._doExit (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._doLeaveArena (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._getExitResult (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._populate (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setMenuButtons (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setMenuButtonsLabels (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setServerSettings (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setServerStats (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._showLeaverAliveWindow (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.cancelClick (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.handleEscKey (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.helpClick (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.onCounterNeedUpdate (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.onWindowClose (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.quitBattleClick (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.settingsClick (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — INHERITS → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu — INHERITS → gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:27Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
