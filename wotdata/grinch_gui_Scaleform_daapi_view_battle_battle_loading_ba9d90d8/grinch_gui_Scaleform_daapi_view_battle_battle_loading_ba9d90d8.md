# grinch.gui.Scaleform.daapi.view.battle.battle_loading runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.battle_loading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:36Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.battle_loading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BattleLoading", 
    "GrinchBattleLoading", 
    "IGrinchController", 
    "absolute_import", 
    "dependency"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_addArenaTypeData", 
    "_dispose", 
    "_formatTipBody", 
    "_formatTipTitle", 
    "_getBattlesCount", 
    "_getSettingsID", 
    "_getViewSettingByID", 
    "_makeVisualTipVO", 
    "_populate", 
    "_setTipsInfo", 
    "gui", 
    "invalidateArenaInfo", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore", 
    "startControl", 
    "stopControl", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseBattleLoadingMeta.BaseBattleLoadingMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._addArenaTypeData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._formatTipBody

- Kind: method
- Signature: (self, tipBody)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tipBody"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._formatTipTitle

- Kind: method
- Signature: (self, tipTitleText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tipTitleText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._getSettingsID

- Kind: method
- Signature: (self, loadingInfo, tip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "loadingInfo", 
      "tip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._getViewSettingByID

- Kind: method
- Signature: (self, settingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._makeVisualTipVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaDP", 
      "tip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._setTipsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_addArenaTypeData", 
    "_grinchController", 
    "_populate", 
    "_setTipsInfo", 
    "invalidateArenaInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading._addArenaTypeData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_loading.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_loading.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading._setTipsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_loading.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_loading.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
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

- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._addArenaTypeData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._formatTipBody (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._formatTipTitle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._getBattlesCount (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._getSettingsID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._getViewSettingByID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._makeVisualTipVO (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading._setTipsInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading.startControl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading.stopControl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading.updateSpaceLoadProgress (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — INHERITS → gui.Scaleform.daapi.view.meta.BaseBattleLoadingMeta.BaseBattleLoadingMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.BattleLoading — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading._addArenaTypeData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading._setTipsInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.GrinchBattleLoading — INHERITS → gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_loading — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:36Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 34 relationships.
