# comp7.gui.Scaleform.daapi.view.battle runtime API

- Module: comp7.gui.Scaleform.daapi.view.battle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:00Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.battle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "BATTLE_CONTEXT_MENU_HANDLER_TYPE", 
    "BATTLE_VIEW_ALIASES", 
    "BattlePageBusinessHandler", 
    "Comp7BattlePage", 
    "Comp7BattlePageBusinessHandler", 
    "ComponentSettings", 
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "shared"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.APP_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.BATTLE_CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EPIC_FULL_STATS", 
    "PLAYERS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.BATTLE_VIEW_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 129, 
  "attribute_names": [
    "ACCURACY_DECORATIVE_CROSSHAIR", 
    "AUTORELOADER_SURGE_WIDGET", 
    "AUXILIARY_ROCKET_LAUNCHER_WIDGET", 
    "BATTLE_DAMAGE_LOG_PANEL", 
    "BATTLE_END_WARNING_PANEL", 
    "BATTLE_HINT", 
    "BATTLE_LEVEL_PANEL", 
    "BATTLE_LOADING", 
    "BATTLE_MESSENGER", 
    "BATTLE_NOTIFIER", 
    "BATTLE_ROYALE_WINNER_CONGRATS", 
    "BATTLE_STATISTIC_DATA_CONTROLLER", 
    "BATTLE_TEAM_PANEL", 
    "BATTLE_TIMER", 
    "BATTLE_VEHICLE_CONFIGURATOR", 
    "BATTLE_VEH_MODULES_CONFIGURATOR_CMP", 
    "BR_PLAYER_STATS_IN_BATTLE", 
    "BR_RESPAWN_MESSAGE_PANEL", 
    "BR_SELECT_RESPAWN", 
    "BR_SHAMROCK_COLLECT", 
    "BR_SHAMROCK_CONTROLLER", 
    "BR_SHAMROCK_SIDEBAR", 
    "BR_TIMERS_PANEL", 
    "BUSTLE_FEED_WIDGET", 
    "CALLOUT_PANEL", 
    "CHARGEABLE_BURST_WIDGET", 
    "CHARGE_SHOT_WIDGET", 
    "COMP7_BANS_PROGRESS_WIDGET", 
    "COMP7_BANS_WIDGET", 
    "COMP7_SIXTH_SENSE_INDICATOR", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_TANK_CAROUSEL_FILTER_POPOVER", 
    "CONCENTRATION_DECORATIVE_CROSSHAIR", 
    "CONCENTRATION_WIDGET", 
    "CONSUMABLES_PANEL", 
    "CORRODING_SHOT_INDICATOR", 
    "CROSSHAIR_PANEL", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INFO_PANEL", 
    "DAMAGE_PANEL", 
    "DEATH_CAM_HUD", 
    "DEBUG_PANEL", 
    "DECORATIVE_CROSSHAIR_PANEL", 
    "DUAL_GUN_PANEL", 
    "EVENT_BUFFS_PANEL", 
    "EVENT_DESTROY_TIMERS_PANEL", 
    "EVENT_OBJECTIVES", 
    "EVENT_POINT_COUNTER", 
    "EVENT_POSTMORTEM_PANEL", 
    "EVENT_STATS", 
    "EVENT_TIMER", 
    "FLAG_NOTIFICATION", 
    "FRAG_CORRELATION_BAR", 
    "FRAG_PANEL", 
    "FULLSCREEN_MAP", 
    "FULL_STATS", 
    "FURY_DECORATIVE_CROSSHAIR", 
    "GAME_MESSAGES_PANEL", 
    "GRINCH_HUD", 
    "HELP_DETAILED", 
    "HINT_PANEL", 
    "HIT_DIRECTION", 
    "KILL_CAM_SOUND_PLAYER", 
    "LOW_CHARGE_SHOT_WIDGET", 
    "MAPS_TRAINING_GOALS", 
    "MAP_INFO_TIP", 
    "MARKERS_2D", 
    "MINIMAP", 
    "NEWBIE_HINT", 
    "OVERHEAT_DECORATIVE_CROSSHAIR", 
    "PENETRATION_PANEL", 
    "PERSONAL_RESERVES_TAB", 
    "PIERCING_DEBUG_PANEL", 
    "PILLBOX_SIEGE_DECORATIVE_CROSSHAIR", 
    "PILLBOX_SIEGE_WIDGET", 
    "PLAYERS_PANEL", 
    "PLAYERS_PANEL_EVENT", 
    "PLAYER_MESSAGES", 
    "POINT_OF_INTEREST_NOTIFICATIONS_PANEL", 
    "POSTMORTEM_INFO_PAGE", 
    "POSTMORTEM_PANEL", 
    "POWER_WIDGET", 
    "PREBATTLE_AMMUNITION_PANEL", 
    "PREBATTLE_TIMER", 
    "PREDICTION_INDICATOR", 
    "PROPELLANT_GUN_WIDGET", 
    "PVE_PLAYER_LIVES", 
    "PVE_PRIMARY_OBJECTIVE", 
    "PVE_PROGRESS_COUNTER", 
    "PVE_SECONDARY_OBJECTIVES", 
    "QUEST_PROGRESS_TOP_VIEW", 
    "RADAR_BUTTON", 
    "RADIAL_MENU", 
    "RECHARGEABLE_NITRO_WIDGET", 
    "REPAIR_POINT_TIMER", 
    "REPORT_BUG", 
    "RIBBONS_PANEL", 
    "ROCKET_ACCELERATOR_INDICATOR", 
    "ROLE_DESCRIPTION", 
    "SHELL_CALIBRATION_WIDGET", 
    "SHELL_PARAMS_SWITCHER_WIDGET", 
    "SIEGE_MODE_INDICATOR", 
    "SIGHT_POINTER_SPOTTED_INDICATOR", 
    "SIGHT_POINTER_UNDER_SCANNING_INDICATOR", 
    "SIGHT_POINTER_WIDGET", 
    "SITUATION_INDICATORS", 
    "SIXTH_SENSE", 
    "SPECTATOR_VIEW", 
    "SPEC_BOOST_MODE_WIDGET", 
    "STAGED_JET_BOOSTERS_WIDGET", 
    "STANCE_DANCE_WIDGET_FIGHT", 
    "STANCE_DANCE_WIDGET_TURBO", 
    "STATIONARY_RELOAD_WIDGET", 
    "STATUS_NOTIFICATIONS_PANEL", 
    "SUPPORT_WEAPON", 
    "TAB_CONTENT", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER", 
    "TARGET_DESIGNATOR_WIDGET", 
    "TEAM_BASES_PANEL", 
    "TEMPERATURE_GUN_HEAT_ZONES_WIDGET", 
    "TEMPERATURE_GUN_OVERHEAT_DECORATIVE_CROSSHAIR", 
    "TEMPERATURE_GUN_OVERHEAT_WIDGET", 
    "TIMERS_PANEL", 
    "UPGRADE_PANEL", 
    "VEHICLE_ERROR_MESSAGES", 
    "VEHICLE_MECHANICS_PANELS", 
    "VEHICLE_MESSAGES", 
    "WHEELED_DASH_WIDGET", 
    "WIDGETS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.BattlePageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_loadPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.BattlePageBusinessHandler._loadPage

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.BattlePageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_Comp7BattlePage__CALLBACK_UPDATE_PERIOD", 
    "_Comp7BattlePage__COMP7_LIGHT_ARENA_BONUS_TYPES", 
    "_Comp7BattlePage__COMP7_RANKED_ARENA_BONUS_TYPES", 
    "_Comp7BattlePage__TIME_TILL_CAMERA_RETURN", 
    "_Comp7BattlePage__handleCalloutDisplayEvent", 
    "_Comp7BattlePage__onArenaPeriodChange", 
    "_Comp7BattlePage__onBattleStarted", 
    "_Comp7BattlePage__onPrebattleInputStateLocked", 
    "_Comp7BattlePage__onSelectionConfirmed", 
    "_Comp7BattlePage__onVehicleChange", 
    "_Comp7BattlePage__onVehicleControlling", 
    "_Comp7BattlePage__processCallout", 
    "_Comp7BattlePage__refreshReturnCallback", 
    "_Comp7BattlePage__returnCamera", 
    "_Comp7BattlePage__sessionProvider", 
    "_Comp7BattlePage__setSelectionConfimed", 
    "_Comp7BattlePage__updateComponentsVisibility", 
    "_Comp7BattlePage__updateCurrVehicleInfo", 
    "_dispose", 
    "_onAvatarCtrlModeChanged", 
    "_onBattleLoadingFinish", 
    "_populate", 
    "_startBattleSession", 
    "_stopBattleSession", 
    "_switchToPostmortem", 
    "_toggleFullStats", 
    "moveSpace", 
    "notifyCursorDragging", 
    "notifyCursorOver3dScene", 
    "showHelp"
  ], 
  "bases": [
    "comp7_core.gui.Scaleform.daapi.view.meta.Comp7BattlePageMeta.Comp7BattlePageMeta"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__handleCalloutDisplayEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onArenaPeriodChange

- Kind: method
- Signature: (self, period, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onBattleStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onPrebattleInputStateLocked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onSelectionConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onVehicleChange

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onVehicleControlling

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__processCallout

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needShow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__refreshReturnCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__returnCamera

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__setSelectionConfimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__updateComponentsVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaPeriod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__updateCurrVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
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
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._onAvatarCtrlModeChanged

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._startBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._stopBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._switchToPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._toggleFullStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isShown", 
      "permanent", 
      "tabAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage.moveSpace

- Kind: method
- Signature: (self, x, y, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage.notifyCursorDragging

- Kind: method
- Signature: (self, isDragging)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDragging"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage.notifyCursorOver3dScene

- Kind: method
- Signature: (self, isOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOver3dScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage.showHelp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.ComponentSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.EVENT_BUS_SCOPE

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

### comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "name", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.Scaleform.daapi.view.battle.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/battle/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/battle/__init__.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.battle.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/battle/__init__.py", 
    "first_line": 23, 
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

- comp7.gui.Scaleform.daapi.view.battle.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.BATTLE_CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.BattlePageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.BattlePageBusinessHandler._loadPage (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.BattlePageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__handleCalloutDisplayEvent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onArenaPeriodChange (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onBattleStarted (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onPrebattleInputStateLocked (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onSelectionConfirmed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onVehicleChange (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__onVehicleControlling (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__processCallout (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__refreshReturnCallback (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__returnCamera (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__setSelectionConfimed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__updateComponentsVisibility (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._Comp7BattlePage__updateCurrVehicleInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._dispose (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._onAvatarCtrlModeChanged (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._onBattleLoadingFinish (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._populate (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._startBattleSession (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._stopBattleSession (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._switchToPostmortem (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage._toggleFullStats (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage.moveSpace (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage.notifyCursorDragging (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage.notifyCursorOver3dScene (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage.showHelp (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.Comp7BattlePage — INHERITS → comp7_core.gui.Scaleform.daapi.view.meta.Comp7BattlePageMeta.Comp7BattlePageMeta (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.ComponentSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.fini (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.getScope (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.init (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadView (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler.setApp (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.battle.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.battle — IMPORTS → comp7.gui.Scaleform.daapi.view.battle.shared (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.battle — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:00Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 59 relationships.
