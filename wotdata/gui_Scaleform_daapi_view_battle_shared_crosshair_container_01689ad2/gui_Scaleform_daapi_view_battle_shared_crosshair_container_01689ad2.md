# gui.Scaleform.daapi.view.battle.shared.crosshair.container runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.crosshair.container
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:48Z
- Symbols: 242
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.crosshair.container

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "AUTOLOADERBOOSTVIEWSOUNDS", 
    "AutoloaderBoostSoundEvents", 
    "BATTLE_VIEW_ALIASES", 
    "BattleReplay", 
    "BattleSharedLayoutType", 
    "CROSSHAIR_VIEW_ID", 
    "CallbackDelayer", 
    "CrosshairPanelContainer", 
    "CrosshairPanelContainerMeta", 
    "DEPTH_OF_Aim", 
    "EVENT_BUS_SCOPE", 
    "ExternalFlashComponent", 
    "ExternalFlashSettings", 
    "FADE_TIMEOUT", 
    "GUI", 
    "GameEvent", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "INGAME_GUI", 
    "InputKeyMode", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PluginsCollection", 
    "RoleHelpPlugin", 
    "WWISE", 
    "_logger", 
    "absolute_import", 
    "app_settings", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "gm_factory", 
    "i18n", 
    "isPlayerAvatar", 
    "logging", 
    "plugins", 
    "settings"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.AUTOLOADERBOOSTVIEWSOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MAX", 
    "PROGRESS", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AutoloaderBoostSoundEvents__EVENTS", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents.play

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.BATTLE_VIEW_ALIASES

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.BattleSharedLayoutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE_PAGE", 
    "CROSSHAIR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "EXTERNAL_FLASH_SETTINGS", 
    "_CrosshairPanelContainer__clearGunMarkers", 
    "_CrosshairPanelContainer__configure", 
    "_CrosshairPanelContainer__exceptionalFadeIn", 
    "_CrosshairPanelContainer__handleRoleHintToggled", 
    "_CrosshairPanelContainer__setGunMarkers", 
    "_CrosshairPanelContainer__toggleFade", 
    "_addPlugins", 
    "_dispose", 
    "_getPlugins", 
    "_populate", 
    "_setSharedLayout", 
    "as_playSound", 
    "clearDistance", 
    "clearMutableDamage", 
    "createExternalComponent", 
    "createGunMarkers", 
    "getDistance", 
    "getPlugins", 
    "getScale", 
    "getViewID", 
    "getZoom", 
    "guiLoader", 
    "invalidateGunMarkers", 
    "sessionProvider", 
    "setDistance", 
    "setGunMarkerColor", 
    "setHasAmmo", 
    "setMutableDamage", 
    "setPosition", 
    "setScale", 
    "setSettings", 
    "setSize", 
    "setViewID", 
    "setZoom", 
    "startPlugins", 
    "stopPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers

- Kind: method
- Signature: (self, gunMarkers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunMarkers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade

- Kind: method
- Signature: (self, isFaded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFaded"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._addPlugins

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._setSharedLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.as_playSound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.clearDistance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.clearMutableDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.createGunMarkers

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markersInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.invalidateGunMarkers

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markersInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setGunMarkerColor

- Kind: method
- Signature: (self, markerType, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerType", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setHasAmmo

- Kind: method
- Signature: (self, hasAmmo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasAmmo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setMutableDamage

- Kind: method
- Signature: (self, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "damage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setSettings

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setViewID

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomFactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "as_addSpeedometerS", 
    "as_autoloaderUpdateS", 
    "as_blinkReloadTimeS", 
    "as_cancelDualGunChargeS", 
    "as_clearAverageDamageS", 
    "as_clearDistanceS", 
    "as_createGunMarkerS", 
    "as_destroyGunMarkerS", 
    "as_hideBoostS", 
    "as_isFadedS", 
    "as_playSound", 
    "as_recreateDeviceS", 
    "as_removeSpeedometerS", 
    "as_runCameraTransitionFxS", 
    "as_setAccuracyStacksProgressS", 
    "as_setAimDamageStageS", 
    "as_setAlternateZoomPositionS", 
    "as_setAmmoStockS", 
    "as_setAutoloaderPercentS", 
    "as_setAutoloaderReloadasPercentS", 
    "as_setAutoloaderReloadingS", 
    "as_setAutoreloaderSurgeStateS", 
    "as_setAuxiliaryRocketLauncherActiveS", 
    "as_setAverageDamageS", 
    "as_setBoostAsPercentS", 
    "as_setBurnoutWarningS", 
    "as_setChargeGunActiveS", 
    "as_setChargeGunStateS", 
    "as_setChargeableBurstModeS", 
    "as_setClipParamsS", 
    "as_setDispersionCircleThicknessS", 
    "as_setDistanceS", 
    "as_setEngineCrushErrorS", 
    "as_setGunMarkerColorS", 
    "as_setGunMarkersIndicatorsS", 
    "as_setHealthS", 
    "as_setIsInControllableReloadS", 
    "as_setLowChargeInitialTimeS", 
    "as_setLowChargeTimeLeftS", 
    "as_setNetSeparatorTypeS", 
    "as_setNetSeparatorVisibleS", 
    "as_setNetTypeS", 
    "as_setNetVisibleS", 
    "as_setReloadBoostBorderBlinkS", 
    "as_setReloadBoostBorderS", 
    "as_setReloadBoostS", 
    "as_setReloadingAsPercentS", 
    "as_setReloadingCounterShownS", 
    "as_setReloadingS", 
    "as_setScaleS", 
    "as_setSecondaryGunMarkerActiveS", 
    "as_setSettingsS", 
    "as_setSharedLayoutS", 
    "as_setShellCalibrationStateS", 
    "as_setShellChangeTimeS", 
    "as_setShotFlyTimesS", 
    "as_setSizeS", 
    "as_setSpeedModeS", 
    "as_setTwinGunMarkerActiveS", 
    "as_setTwinGunMarkerStateS", 
    "as_setViewS", 
    "as_setZoomS", 
    "as_showBoostS", 
    "as_showPenetrationFxS", 
    "as_showShotS", 
    "as_startDualGunChargingS", 
    "as_stopBurnoutWarningS", 
    "as_stopEngineCrushErrorS", 
    "as_updateAmmoStateS", 
    "as_updateBurnoutS", 
    "as_updateDualGunMarkerStateS", 
    "as_updatePlayerInfoS", 
    "as_updateScaleWidgetS", 
    "as_updateSpeedS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_addSpeedometerS

- Kind: method
- Signature: (self, maxSpeedNormalMode, maxSpeedSpeedMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "maxSpeedNormalMode", 
      "maxSpeedSpeedMode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_autoloaderUpdateS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "isCritical", 
      "isTimerOn", 
      "isRedText"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_blinkReloadTimeS

- Kind: method
- Signature: (self, blinkType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blinkType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_cancelDualGunChargeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_clearAverageDamageS

- Kind: method
- Signature: (self, immediate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_clearDistanceS

- Kind: method
- Signature: (self, immediate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_createGunMarkerS

- Kind: method
- Signature: (self, viewID, linkage, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewID", 
      "linkage", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_destroyGunMarkerS

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_hideBoostS

- Kind: method
- Signature: (self, showAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showAnimation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_isFadedS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_playSound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_recreateDeviceS

- Kind: method
- Signature: (self, offsetX, offsetY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offsetX", 
      "offsetY"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_removeSpeedometerS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_runCameraTransitionFxS

- Kind: method
- Signature: (self, direction, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "direction", 
      "duration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAccuracyStacksProgressS

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAimDamageStageS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAlternateZoomPositionS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAmmoStockS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "quantityInClip", 
      "clipState", 
      "clipReloaded"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderPercentS

- Kind: method
- Signature: (self, percent, sec, isCritical, isTimerOn, isTimerRed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "percent", 
      "sec", 
      "isCritical", 
      "isTimerOn", 
      "isTimerRed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderReloadasPercentS

- Kind: method
- Signature: (self, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "percent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderReloadingS

- Kind: method
- Signature: (self, duration, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "duration", 
      "baseTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoreloaderSurgeStateS

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAuxiliaryRocketLauncherActiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAverageDamageS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setBoostAsPercentS

- Kind: method
- Signature: (self, percent, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "percent", 
      "duration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setBurnoutWarningS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeGunActiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeGunStateS

- Kind: method
- Signature: (self, progress, stacks, isShootBlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progress", 
      "stacks", 
      "isShootBlock"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeableBurstModeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setClipParamsS

- Kind: method
- Signature: (self, clipCapacity, burst, reloadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clipCapacity", 
      "burst", 
      "reloadingType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setDispersionCircleThicknessS

- Kind: method
- Signature: (self, isBold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBold"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setDistanceS

- Kind: method
- Signature: (self, dist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dist"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setEngineCrushErrorS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setGunMarkerColorS

- Kind: method
- Signature: (self, name, colorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "colorName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setGunMarkersIndicatorsS

- Kind: method
- Signature: (self, indicators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicators"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setHealthS

- Kind: method
- Signature: (self, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "percent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setIsInControllableReloadS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setLowChargeInitialTimeS

- Kind: method
- Signature: (self, baseTime, lowChargeTime, almostFinishedTime, lowChargeCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "baseTime", 
      "lowChargeTime", 
      "almostFinishedTime", 
      "lowChargeCap"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setLowChargeTimeLeftS

- Kind: method
- Signature: (self, timeLeft, state, isReplay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "state", 
      "isReplay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetSeparatorTypeS

- Kind: method
- Signature: (self, netSeparatorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "netSeparatorType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetSeparatorVisibleS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetTypeS

- Kind: method
- Signature: (self, netType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "netType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetVisibleS

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mask"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostBorderBlinkS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostBorderS

- Kind: method
- Signature: (self, boostVisible, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "boostVisible", 
      "active"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingAsPercentS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "time", 
      "percent", 
      "isReloading", 
      "isShotAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingCounterShownS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "duration", 
      "baseTime", 
      "startTime", 
      "isReloading", 
      "isShotAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setScaleS

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSecondaryGunMarkerActiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSettingsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSharedLayoutS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShellCalibrationStateS

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mask"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShellChangeTimeS

- Kind: method
- Signature: (self, quickChangerIsActive, intuitionCooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quickChangerIsActive", 
      "intuitionCooldown"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShotFlyTimesS

- Kind: method
- Signature: (self, shotFlyTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotFlyTimes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSizeS

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSpeedModeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setTwinGunMarkerActiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setTwinGunMarkerStateS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setViewS

- Kind: method
- Signature: (self, viewId, settingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewId", 
      "settingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setZoomS

- Kind: method
- Signature: (self, zoomStr, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoomStr", 
      "zoomFactor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showBoostS

- Kind: method
- Signature: (self, duration, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "duration", 
      "baseTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showPenetrationFxS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showShotS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_startDualGunChargingS

- Kind: method
- Signature: (self, timeLeft, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "totalTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_stopBurnoutWarningS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_stopEngineCrushErrorS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateAmmoStateS

- Kind: method
- Signature: (self, ammoState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateBurnoutS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateDualGunMarkerStateS

- Kind: method
- Signature: (self, markerState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updatePlayerInfoS

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateScaleWidgetS

- Kind: method
- Signature: (self, positionValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "positionValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateSpeedS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.DEPTH_OF_Aim

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ExternalFlashComponent__invokeUnregisterEvent", 
    "_ExternalFlashComponent__tryToInvokeRegisterEvent", 
    "afterCreate", 
    "alias", 
    "close", 
    "createExternalComponent", 
    "getScale", 
    "getSize", 
    "invokeRegisterComponentForReplay", 
    "owner", 
    "setOwner", 
    "setScale", 
    "setSize", 
    "startPlugins"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.invokeRegisterComponentForReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.owner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setOwner

- Kind: method
- Signature: (self, owner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "owner"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExternalFlashSettings(alias, url, rootPath, initCallback)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "initCallback", 
    "rootPath", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExternalFlashSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExternalFlashSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.initCallback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.rootPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.FADE_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.GameEvent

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1091, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.InputKeyMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PluginsCollection__initArgs", 
    "_PluginsCollection__parentObjRef", 
    "_PluginsCollection__plugins", 
    "_invoke", 
    "addPlugins", 
    "fini", 
    "getPlugin", 
    "init", 
    "removePlugins", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection._invoke

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.addPlugins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plugins", 
      "autoStart"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.removePlugins

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_BATTLES_COUNT", 
    "_HINTS_COUNT", 
    "_RoleHelpPlugin__callbackDelayer", 
    "_RoleHelpPlugin__getIsObserver", 
    "_RoleHelpPlugin__handleBattleLoading", 
    "_RoleHelpPlugin__handleLoadView", 
    "_RoleHelpPlugin__handleRoleToggleEvent", 
    "_RoleHelpPlugin__hide", 
    "_RoleHelpPlugin__initSettings", 
    "_RoleHelpPlugin__isActive", 
    "_RoleHelpPlugin__isInDisplayPeriod", 
    "_RoleHelpPlugin__isShown", 
    "_RoleHelpPlugin__isVisible", 
    "_RoleHelpPlugin__settings", 
    "_RoleHelpPlugin__showHint", 
    "_RoleHelpPlugin__vehicleCD", 
    "_getHint", 
    "_sessionProvider", 
    "isActive", 
    "isAvailableInSettings", 
    "isAvailableToShow", 
    "isSuitable", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__getIsObserver

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleLoadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleRoleToggleEvent

- Kind: method
- Signature: (isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__initSettings

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__showHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isAvailableInSettings

- Kind: method
- Signature: (cls, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isAvailableToShow

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container._logger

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- gui.Scaleform.daapi.view.battle.shared.crosshair.container.AUTOLOADERBOOSTVIEWSOUNDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents.play (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.BattleSharedLayoutType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_addSpeedometerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_autoloaderUpdateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_blinkReloadTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_cancelDualGunChargeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_clearAverageDamageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_clearDistanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_createGunMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_destroyGunMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_hideBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_isFadedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_recreateDeviceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_removeSpeedometerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_runCameraTransitionFxS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAccuracyStacksProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAimDamageStageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAlternateZoomPositionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAmmoStockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderReloadasPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderReloadingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoreloaderSurgeStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAuxiliaryRocketLauncherActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAverageDamageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setBoostAsPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setBurnoutWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeGunActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeGunStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeableBurstModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setClipParamsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setDispersionCircleThicknessS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setDistanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setEngineCrushErrorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setGunMarkerColorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setGunMarkersIndicatorsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setHealthS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setIsInControllableReloadS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setLowChargeInitialTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setLowChargeTimeLeftS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetSeparatorTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetSeparatorVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostBorderBlinkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostBorderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingAsPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingCounterShownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setScaleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSecondaryGunMarkerActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSharedLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShellCalibrationStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShellChangeTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShotFlyTimesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSpeedModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setTwinGunMarkerActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setTwinGunMarkerStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setZoomS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showPenetrationFxS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showShotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_startDualGunChargingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_stopBurnoutWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_stopEngineCrushErrorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateAmmoStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateBurnoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateDualGunMarkerStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updatePlayerInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateScaleWidgetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta — INHERITS → gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__configure (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._setSharedLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.as_playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.clearDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.clearMutableDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.createGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getZoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.invalidateGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setGunMarkerColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setHasAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setMutableDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setZoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.stopPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.invokeRegisterComponentForReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.owner (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — INHERITS → gui.Scaleform.daapi.view.external_components.IExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.initCallback (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.rootPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.InputKeyMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.removePlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__getIsObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleLoadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleRoleToggleEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__initSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isAvailableInSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isAvailableToShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:48Z | runtime_introspection | Read-only REPL inventory: 242 symbols and 248 relationships.
