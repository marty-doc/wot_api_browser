# grinch.gui.Scaleform.daapi.view.battle.ribbons_panel runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.ribbons_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:41Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPES", 
    "BattleRibbonsPanel", 
    "GRINCH_BATTLE_EFFICIENCY_TYPES", 
    "GrinchRibbonsPanel", 
    "R", 
    "TYPE_CHECKING", 
    "_RIBBON_SOUNDS_ENABLED", 
    "_SOUNDS", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "ribbons_aggregator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BATTLE_EFFICIENCY_TYPES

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon

- Kind: method
- Signature: (self, ribbon, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference

- Kind: method
- Signature: (self, settingName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._canBeShown

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.addVehicleInfo

- Kind: method
- Signature: (self, vo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onHide

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onShow

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.userPreferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GRINCH_BATTLE_EFFICIENCY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "BASE_DEFENDER_BONUS", 
    "BLIZZARD_CAUSED_DAMAGE", 
    "DAMAGED_BY_BLIZZARD", 
    "DAMAGED_BY_DART", 
    "DAMAGED_BY_SNOWSTORM", 
    "DART_DAMAGE_CAUSED", 
    "MISSILE_DAMAGE_CAUSED", 
    "MISSILE_DAMAGE_RECEIVED", 
    "PRESENTS_DELIVERY", 
    "RAGE", 
    "SONAR_CAUSED_DAMAGE", 
    "SONAR_DAMAGE", 
    "TURRET_DEALT_DAMAGE", 
    "TURRET_DESTROYED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SHOW_GRINCH_RIBBON_BLEED_SOUND_NOTIFICATION", 
    "_SHOW_GRINCH_RIBBON_HEAL_SOUND_NOTIFICATION", 
    "_SHOW_GRINCH_RIBBON_SNOWSTORM_SOUND_NOTIFICATION", 
    "_SOUND_NOTIFICATIONS", 
    "_getNotification", 
    "_getRibbonsConfig", 
    "_playSound", 
    "onChange", 
    "onShow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._getNotification

- Kind: method
- Signature: (self, ribbonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._getRibbonsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._playSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel.onChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel", 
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
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel.onShow

- Kind: method
- Signature: (self, ribbonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_panel.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel._RIBBON_SOUNDS_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BATTLE_EFFICIENCY_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._canBeShown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._onSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.addVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getCtrlScope (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onHide (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onShow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.isVisible (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.userPreferences (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — INHERITS → gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GRINCH_BATTLE_EFFICIENCY_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._getNotification (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._playSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel.onChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel.onShow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel — IMPORTS → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:41Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 41 relationships.
