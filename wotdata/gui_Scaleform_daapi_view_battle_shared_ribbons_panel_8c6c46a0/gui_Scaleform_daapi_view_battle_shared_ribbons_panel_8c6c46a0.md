# gui.Scaleform.daapi.view.battle.shared.ribbons_panel runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.ribbons_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:24Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_LISTENER_SCOPE", 
    "BATTLE_EVENTS", 
    "BattleRibbonsPanel", 
    "DAMAGE_SOURCE", 
    "EVENT_BUS_SCOPE", 
    "GRAPHICS", 
    "GameEvent", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "R", 
    "RibbonsPanelMeta", 
    "VEHICLE_VIEW_STATE_ID_TO_WEATHER_ZONE_NAME", 
    "_ADDITIONAL_USER_SETTINGS", 
    "_BATTLE_EVENTS_SETTINGS_TO_BATTLE_EFFICIENCY_TYPES", 
    "_BET", 
    "_BRL", 
    "_CHANGE_RIBBON_SOUND_NAME", 
    "_DISPLAY_PRECONDITIONS", 
    "_HIDE_RIBBON_SOUND_NAME", 
    "_RIBBONS_FMTS", 
    "_RIBBON_SOUNDS_ENABLED", 
    "_SHOW_RIBBON_EXP_SOUND_NAME", 
    "_SHOW_RIBBON_SOUND_NAME", 
    "_SOUNDS", 
    "_baseRibbonFormatter", 
    "_criticalHitRibbonFormatter", 
    "_enemiesStunRibbonFormatter", 
    "_enemyDetectionRibbonFormatter", 
    "_epicEventRibbonFormatter", 
    "_formatCounter", 
    "_getVehicleData", 
    "_healthAddedFormatter", 
    "_killRibbonFormatter", 
    "_logger", 
    "_perkRibbonFormatter", 
    "_receivedCriticalHitRibbonFormatter", 
    "_receivedRamRibbonFormatter", 
    "_singleVehRibbonFormatter", 
    "_weatherZoneRibbonFormatter", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "isBattleRoyale", 
    "isLowPreset", 
    "isSpawnedBot", 
    "logging", 
    "ribbons_aggregator", 
    "tankmen", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ARENA_LISTENER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BATTLE_EVENTS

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon

- Kind: method
- Signature: (self, ribbon, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference

- Kind: method
- Signature: (self, settingName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._canBeShown

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.addVehicleInfo

- Kind: method
- Signature: (self, vo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onHide

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onShow

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel", 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.userPreferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.DAMAGE_SOURCE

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "chatCommand", 
      "durationMS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatCommands", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_addBattleEfficiencyEventS", 
    "as_resetS", 
    "as_setSettingsS", 
    "as_setupS", 
    "as_updateBattleEfficiencyEventS", 
    "onChange", 
    "onHide", 
    "onShow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_addBattleEfficiencyEventS

- Kind: method
- Signature: (self, ribbonType, ribbonId, leftFieldStr, vehName, vehType, rightFieldStr, bonusLabelIndex, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "ribbonType", 
      "ribbonId", 
      "leftFieldStr", 
      "vehName", 
      "vehType", 
      "rightFieldStr", 
      "bonusLabelIndex", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RibbonsPanelMeta.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_resetS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RibbonsPanelMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_setSettingsS

- Kind: method
- Signature: (self, isVisible, isExtendedAnim, isWithRibbonName, isWithVehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isExtendedAnim", 
      "isWithRibbonName", 
      "isWithVehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RibbonsPanelMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_setupS

- Kind: method
- Signature: (self, items, isExtendedAnim, isVisible, isWithRibbonName, isWithVehName, bonusLabels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "items", 
      "isExtendedAnim", 
      "isVisible", 
      "isWithRibbonName", 
      "isWithVehName", 
      "bonusLabels"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RibbonsPanelMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_updateBattleEfficiencyEventS

- Kind: method
- Signature: (self, ribbonType, ribbonId, leftFieldStr, vehName, vehType, rightFieldStr, bonusLabelIndex, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "ribbonType", 
      "ribbonId", 
      "leftFieldStr", 
      "vehName", 
      "vehType", 
      "rightFieldStr", 
      "bonusLabelIndex", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RibbonsPanelMeta.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onChange

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RibbonsPanelMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onHide

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RibbonsPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onShow

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RibbonsPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._BET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "ARMOR", 
    "ASSIST", 
    "ASSIST_BY_ABILITY", 
    "ASSIST_SPOT", 
    "ASSIST_STUN", 
    "ASSIST_TRACK", 
    "BASE_CAPTURE_BLOCKED", 
    "BERSERKER", 
    "BURN", 
    "CAPTURE", 
    "COMMANDER_COORDINATION", 
    "COMMANDER_EAGLE_EYE", 
    "COMMANDER_EMERGENCY", 
    "COMMANDER_HOLD_LINE", 
    "COMMANDER_STAY_SHARP", 
    "COMMANDER_TUTOR", 
    "CRITS", 
    "DAMAGE", 
    "DAMAGE_BY_AIRSTRIKE", 
    "DAMAGE_BY_ARTILLERY", 
    "DAMAGE_BY_BATTLESHIP", 
    "DAMAGE_BY_DESTROYER", 
    "DAMAGE_BY_MINEFIELD", 
    "DEALT_DMG_BY_CLING_BRANDER", 
    "DEALT_DMG_BY_CORRODING_SHOT", 
    "DEALT_DMG_BY_FIRE_CIRCLE", 
    "DEALT_DMG_BY_THUNDER_STRIKE", 
    "DEATH_ZONE", 
    "DEFENCE", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DESTRUCTION", 
    "DETECTION", 
    "DRIVER_BULLETPROOF", 
    "DRIVER_MOTOR_EXPERT", 
    "DRIVER_SUSPENSION_REPAIR", 
    "ENEMY_SECTOR_CAPTURED", 
    "FIRE_DAMAGE_ZONE", 
    "GUNNER_FOCUS", 
    "GUNNER_LONE_WOLF", 
    "HE_ROCKET", 
    "LOADER_DESPERADO", 
    "LOADER_INTUITION", 
    "LOADER_MELEE", 
    "LOADER_SECOND_CHANCE", 
    "MINEFIELD_ZONE", 
    "PERK", 
    "RADIOMAN_EXPERT", 
    "RADIOMAN_SIDE_BY_SIDE", 
    "RADIOMAN_THREAT_SEARCH", 
    "RAM", 
    "RECEIVED_BURN", 
    "RECEIVED_BY_AIRSTRIKE", 
    "RECEIVED_BY_ARTILLERY", 
    "RECEIVED_BY_CLING_BRANDER", 
    "RECEIVED_BY_CORRODING_SHOT", 
    "RECEIVED_BY_DEATH_ZONE", 
    "RECEIVED_BY_FIRE_CIRCLE", 
    "RECEIVED_BY_MINEFIELD", 
    "RECEIVED_BY_SMOKE", 
    "RECEIVED_BY_THUNDER_STRIKE", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "RECEIVED_DMG_BY_SPAWNED_BOT", 
    "RECEIVED_HE_ROCKET", 
    "RECEIVED_RAM", 
    "RECEIVED_WORLD_COLLISION", 
    "SPAWNED_BOT_DMG", 
    "STATIC_DEATH_ZONE", 
    "STUN", 
    "TEAM_DESTRUCTION", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_RECOVERY", 
    "WEATHER_ZONE", 
    "WORLD_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._BRL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BASE_BONUS_LABEL", 
    "NO_BONUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._CHANGE_RIBBON_SOUND_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._HIDE_RIBBON_SOUND_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._RIBBON_SOUNDS_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._SHOW_RIBBON_EXP_SOUND_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._SHOW_RIBBON_SOUND_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._baseRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._criticalHitRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._enemiesStunRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._enemyDetectionRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._epicEventRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._formatCounter

- Kind: function
- Signature: (counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._getVehicleData

- Kind: function
- Signature: (arenaDP, vehArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaDP", 
      "vehArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._healthAddedFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._killRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._perkRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._receivedCriticalHitRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._receivedRamRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._singleVehRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._weatherZoneRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.isBattleRoyale

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.isLowPreset

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.isSpawnedBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ARENA_LISTENER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BATTLE_EVENTS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.userPreferences (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — INHERITS → gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.DAMAGE_SOURCE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_addBattleEfficiencyEventS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_resetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_setupS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_updateBattleEfficiencyEventS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel._BET — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel._BRL — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:24Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 131 relationships.
