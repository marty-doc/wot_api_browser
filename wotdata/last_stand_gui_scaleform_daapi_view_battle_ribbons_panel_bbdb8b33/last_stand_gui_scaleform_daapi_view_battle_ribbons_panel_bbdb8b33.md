# last_stand.gui.scaleform.daapi.view.battle.ribbons_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.ribbons_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:02Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_EVENTS", 
    "BattleRibbonsPanel", 
    "BigWorld", 
    "CallbackDelayer", 
    "DAMAGE_SOURCE", 
    "LSBattleRibbonsPanel", 
    "LS_BATTLE_EFFICIENCY_TYPES", 
    "R", 
    "_DELAYED_RIBBONS_UPDATE_PERIOD", 
    "absolute_import", 
    "backport", 
    "getVehicleRole", 
    "ribbons_aggregator", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BATTLE_EVENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_CAPTURE", 
    "BASE_CAPTURE_DROP", 
    "BLOCKED_DAMAGE", 
    "CREW_PERKS", 
    "ENEMIES_STUN", 
    "ENEMY_ASSIST_STUN", 
    "ENEMY_BURNING", 
    "ENEMY_CRITICAL_HIT", 
    "ENEMY_DETECTION", 
    "ENEMY_DETECTION_DAMAGE", 
    "ENEMY_HP_DAMAGE", 
    "ENEMY_KILL", 
    "ENEMY_RAM_ATTACK", 
    "ENEMY_TRACK_DAMAGE", 
    "ENEMY_WORLD_COLLISION", 
    "EVENT_NAME", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "SHOW_IN_BATTLE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BattleRibbonsPanel__addRibbon", 
    "_BattleRibbonsPanel__checkControllingOwnVehicle", 
    "_BattleRibbonsPanel__checkUserPreferences", 
    "_BattleRibbonsPanel__invalidateRibbon", 
    "_BattleRibbonsPanel__onGUIVisibilityChanged", 
    "_BattleRibbonsPanel__onRibbonAdded", 
    "_BattleRibbonsPanel__onRibbonUpdated", 
    "_BattleRibbonsPanel__playSound", 
    "_BattleRibbonsPanel__setUserPrefference", 
    "_BattleRibbonsPanel__setupView", 
    "_BattleRibbonsPanel__updateRibbon", 
    "_canBeShown", 
    "_dispose", 
    "_getRibbonFormatter", 
    "_getRibbonsConfig", 
    "_onSettingsChanged", 
    "_populate", 
    "_processDelayedRibbons", 
    "_shouldShowRibbon", 
    "addVehicleInfo", 
    "getBattleEventsSettingsToBattleEfficiencyTypes", 
    "getCtrlScope", 
    "isVisible", 
    "onChange", 
    "onHide", 
    "onShow", 
    "sessionProvider", 
    "settingsCore", 
    "updateVehiclesInfo", 
    "userPreferences"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "ribbonID", 
      "ribbonType", 
      "leftFieldStr", 
      "vehName", 
      "vehType", 
      "rightFieldStr", 
      "bonusRibbonLabelID", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon

- Kind: method
- Signature: (self, ribbon, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ribbon", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference

- Kind: method
- Signature: (self, settingName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "ribbonID", 
      "ribbonType", 
      "leftFieldStr", 
      "vehName", 
      "vehType", 
      "rightFieldStr", 
      "bonusRibbonLabelID", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._canBeShown

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.addVehicleInfo

- Kind: method
- Signature: (self, vo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onHide

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onShow

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.userPreferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.DAMAGE_SOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ARTILLERY", 
    "BOMBERS", 
    "HIDE", 
    "PLAYER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_LSBattleRibbonsPanel__setUserSettings", 
    "_canBeShown", 
    "_delayedRibbonsUpdate", 
    "_dispose", 
    "_getRibbonFormatter", 
    "_getRibbonsConfig", 
    "_onPostMortemSwitched", 
    "_onRespawnBaseMoving", 
    "_onSettingsChanged", 
    "_populate", 
    "_shouldShowRibbon", 
    "aggregator", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._LSBattleRibbonsPanel__setUserSettings

- Kind: method
- Signature: (self, settingName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._canBeShown

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._delayedRibbonsUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._getRibbonFormatter

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._getRibbonsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._shouldShowRibbon

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel.aggregator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LS_BATTLE_EFFICIENCY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "LS_AOE_BURN", 
    "LS_AOE_DAMAGE", 
    "LS_AOE_DAMAGE_RECEIVED", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DMG_VAMPIRE", 
    "LS_DMG_VAMPIRE_RECEIVED", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_HEAL_SITUATIONAL", 
    "LS_MODULES_DAMAGE_BLOCKED", 
    "LS_NITRO_ACTIVATED", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_REPAIR", 
    "LS_REPAIR_BY_OTHER", 
    "LS_REPAIR_OTHER", 
    "LS_REPAIR_VEHICLE_BY_OBELISK", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel._DELAYED_RIBBONS_UPDATE_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.getVehicleRole

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_vehicle_role_helper.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BATTLE_EVENTS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._canBeShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getCtrlScope (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onChange (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onHide (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onShow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.isVisible (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.userPreferences (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — INHERITS → gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.DAMAGE_SOURCE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._LSBattleRibbonsPanel__setUserSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._canBeShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._delayedRibbonsUpdate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._getRibbonFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._shouldShowRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel.aggregator (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LS_BATTLE_EFFICIENCY_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:02Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 57 relationships.
