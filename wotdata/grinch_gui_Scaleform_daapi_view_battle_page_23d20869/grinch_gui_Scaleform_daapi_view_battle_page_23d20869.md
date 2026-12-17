# grinch.gui.Scaleform.daapi.view.battle.page runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:40Z
- Symbols: 156
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BATTLE_VIEW_ALIASES", 
    "BattleHintQueueParams", 
    "CONST_CONTAINER", 
    "CTRL_MODE_NAME", 
    "ComponentsConfig", 
    "CrosshairPanelContainer", 
    "DynamicAliases", 
    "GrinchBattleHint", 
    "GrinchBattleHintsQueue", 
    "GrinchBattlePage", 
    "GrinchEquipmentKeyBinder", 
    "GrinchMarkersManager", 
    "KillCamMarkersManager", 
    "SharedPage", 
    "_CONFIG", 
    "_EXTERNAL_COMPONENTS", 
    "absolute_import", 
    "battle_hints", 
    "grinchCreateDamageIndicator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.BATTLE_VIEW_ALIASES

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

### grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_hintClass", 
    "_maxSize", 
    "_name", 
    "_queueClass", 
    "_queueId", 
    "_withFadeOut", 
    "createHint", 
    "createQueue", 
    "queueId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams.createHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "component", 
      "history", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams.createQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams.queueId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams"
}

### grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ComponentsConfig__doAdd", 
    "getConfig", 
    "getViewsConfig", 
    "overrideViews"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig._ComponentsConfig__doAdd

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.getViewsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.overrideViews

- Kind: method
- Signature: (self, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "override"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer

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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers

- Kind: method
- Signature: (self, gunMarkers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade

- Kind: method
- Signature: (self, isFaded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._addPlugins

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._setSharedLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.as_playSound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.clearDistance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.clearMutableDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.createGunMarkers

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.invalidateGunMarkers

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setGunMarkerColor

- Kind: method
- Signature: (self, markerType, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setHasAmmo

- Kind: method
- Signature: (self, hasAmmo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setMutableDamage

- Kind: method
- Signature: (self, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setSettings

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setViewID

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer", 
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

### grinch.gui.Scaleform.daapi.view.battle.page.DynamicAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GRINCH_BATTLE_HINT", 
    "GRINCH_EQUIPMENT_BINDER", 
    "GRINCH_HIT_DIRECTION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPriority", 
    "show"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.queues.BattleHint"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint.getPriority

- Kind: method
- Signature: (self, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHintsQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHintsQueue.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_canShowPostmortemTips", 
    "_changeCtrlMode", 
    "_getComponentsVideoModeSwitching", 
    "_handleGUIToggled", 
    "_handleHelpEvent", 
    "_handleRadialMenuCmd", 
    "_handleToggleFullStats", 
    "_handleToggleFullStatsPersonalReserves", 
    "_handleToggleFullStatsQuestProgress", 
    "_onBattleLoadingFinish", 
    "_onBattleLoadingStart", 
    "_onKillCamSimulationFinish", 
    "_onKillCamSimulationStart", 
    "_onPostMortemSwitched", 
    "_processCallout"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._canShowPostmortemTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._getComponentsVideoModeSwitching

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleGUIToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleHelpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleRadialMenuCmd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleToggleFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleToggleFullStatsPersonalReserves

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleToggleFullStatsQuestProgress

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onBattleLoadingStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onKillCamSimulationFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onKillCamSimulationStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._processCallout

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needShow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/page.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_addListeners", 
    "_createKeyBinding", 
    "_getNewCommand", 
    "_onEquipmentAdded", 
    "_onMappingChanged", 
    "_rebindKeys", 
    "_removeListeners", 
    "_sessionProvider", 
    "getAlias", 
    "handleAmmoKey", 
    "handleEquipmentKey", 
    "isActive", 
    "keysOffset"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._createKeyBinding

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._getNewCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._onMappingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._rebindKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.handleEquipmentKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_key_binder.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder"
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.keysOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder"
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.GrinchMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.GrinchMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/manager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "_SharedPage__destroyTimersListener", 
    "_SharedPage__handleBattleLoading", 
    "_SharedPage__handleCalloutDisplayEvent", 
    "_SharedPage__handleDeathCamHiddenEvent", 
    "_SharedPage__handleDeathCamSpectatorModeEvent", 
    "_SharedPage__handleHideBtnHint", 
    "_SharedPage__handleHideCursor", 
    "_SharedPage__handleHideExternals", 
    "_SharedPage__handleLobbyEvent", 
    "_SharedPage__handleShowBtnHint", 
    "_SharedPage__handleShowCursor", 
    "_SharedPage__handleShowExternals", 
    "_SharedPage__isOptionalComponentVisible", 
    "_SharedPage__onCrosshairViewChanged", 
    "_SharedPage__onKillCamStateChanged", 
    "_SharedPage__onSettingsChanged", 
    "_SharedPage__onSettingsReady", 
    "_SharedPage__prebattleHints", 
    "_SharedPage__setArtyShotIndicatorFlag", 
    "_SharedPage__settingsCore", 
    "_SharedPage__toggleDebugPiercingPanel", 
    "_addDefaultHitDirectionController", 
    "_canShowPostmortemTips", 
    "_changeCtrlMode", 
    "_dispose", 
    "_handleGUIToggled", 
    "_handleHelpEvent", 
    "_handleRadialMenuCmd", 
    "_handleToggleFullStats", 
    "_handleToggleFullStatsPersonalReserves", 
    "_handleToggleFullStatsQuestProgress", 
    "_hasBattleMessenger", 
    "_onAvatarCtrlModeChanged", 
    "_onBattleLoadingFinish", 
    "_onBattleLoadingStart", 
    "_onDestroyTimerFinish", 
    "_onDestroyTimerStart", 
    "_onKillCamCtrlModeActivated", 
    "_onKillCamSimulationFinish", 
    "_onKillCamSimulationStart", 
    "_onPostMortemReload", 
    "_onPostMortemSwitched", 
    "_onRegisterFlashComponent", 
    "_onRespawnBaseMoving", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_processCallout", 
    "_processHint", 
    "_reloadPostmortem", 
    "_setComponentsVisibility", 
    "_setComponentsVisibilityWithFade", 
    "_setupLayout", 
    "_startBattleSession", 
    "_stopBattleSession", 
    "_switchToPostmortem", 
    "_toggleGuiVisible", 
    "gameplay", 
    "hideEverythingButTimer", 
    "isGuiVisible", 
    "reload", 
    "restoreFromPrebattleHighlights", 
    "sessionProvider", 
    "setComponentsVisibilityWithFade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__destroyTimersListener

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleCalloutDisplayEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleDeathCamHiddenEvent

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleHideBtnHint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleHideCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleHideExternals

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleLobbyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleShowBtnHint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleShowCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleShowExternals

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__isOptionalComponentVisible

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__onKillCamStateChanged

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__onSettingsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__setArtyShotIndicatorFlag

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__toggleDebugPiercingPanel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._addDefaultHitDirectionController

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._canShowPostmortemTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._dispose

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleGUIToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleHelpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleRadialMenuCmd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleToggleFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleToggleFullStatsPersonalReserves

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleToggleFullStatsQuestProgress

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._hasBattleMessenger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onAvatarCtrlModeChanged

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onBattleLoadingStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onDestroyTimerFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onDestroyTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onKillCamCtrlModeActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onKillCamSimulationFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onKillCamSimulationStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onPostMortemReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._populate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._processCallout

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needShow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._processHint

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needShow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._reloadPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._setComponentsVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "visible", 
      "hidden"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._setComponentsVisibilityWithFade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "visible", 
      "hidden"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._setupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._startBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._stopBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._switchToPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._toggleGuiVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.hideEverythingButTimer

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.isGuiVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.restoreFromPrebattleHighlights

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.setComponentsVisibilityWithFade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.page.SharedPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "visible", 
      "hidden"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/page.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.page._CONFIG

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ComponentsConfig__config", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_ComponentsConfig__viewsConfig", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### grinch.gui.Scaleform.daapi.view.battle.page.grinchCreateDamageIndicator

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
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/indicators.py", 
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

- grinch.gui.Scaleform.daapi.view.battle.page.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams.createHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams.createQueue (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams.queueId (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.page.BattleHintQueueParams — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.ALL (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.getIterator (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.hasKey (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.hasValue (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig._ComponentsConfig__doAdd (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.getConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.getViewsConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.overrideViews (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.ComponentsConfig — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__configure (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._addPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._getPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer._setSharedLayout (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.as_playSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.clearDistance (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.clearMutableDamage (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.createExternalComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.createGunMarkers (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getDistance (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getScale (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getViewID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.getZoom (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.invalidateGunMarkers (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setDistance (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setGunMarkerColor (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setHasAmmo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setMutableDamage (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setPosition (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setScale (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setSize (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setViewID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.setZoom (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.startPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer.stopPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.CrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.DynamicAliases — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHintsQueue.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHintsQueue — INHERITS → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint.getPriority (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint.show (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattleHint — INHERITS → gui.battle_control.controllers.battle_hints.queues.BattleHint (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._canShowPostmortemTips (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._changeCtrlMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._getComponentsVideoModeSwitching (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleGUIToggled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleHelpEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleRadialMenuCmd (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleToggleFullStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleToggleFullStatsPersonalReserves (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._handleToggleFullStatsQuestProgress (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onBattleLoadingFinish (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onBattleLoadingStart (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onKillCamSimulationFinish (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onKillCamSimulationStart (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._onPostMortemSwitched (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage._processCallout (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchBattlePage — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.SharedPage (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._addListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._createKeyBinding (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._getNewCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._onEquipmentAdded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._onMappingChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._rebindKeys (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder._removeListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.getAlias (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.handleAmmoKey (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.handleEquipmentKey (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.isActive (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder.keysOffset (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchEquipmentKeyBinder — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchMarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.GrinchMarkersManager._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.GrinchMarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__destroyTimersListener (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleBattleLoading (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleCalloutDisplayEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleDeathCamHiddenEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleHideBtnHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleHideCursor (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleHideExternals (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleLobbyEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleShowBtnHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleShowCursor (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__handleShowExternals (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__isOptionalComponentVisible (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__onCrosshairViewChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__onKillCamStateChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__onSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__onSettingsReady (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__setArtyShotIndicatorFlag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._SharedPage__toggleDebugPiercingPanel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._addDefaultHitDirectionController (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._canShowPostmortemTips (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._changeCtrlMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleGUIToggled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleHelpEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleRadialMenuCmd (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleToggleFullStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleToggleFullStatsPersonalReserves (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._handleToggleFullStatsQuestProgress (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._hasBattleMessenger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onAvatarCtrlModeChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onBattleLoadingFinish (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onBattleLoadingStart (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onDestroyTimerFinish (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onDestroyTimerStart (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onKillCamCtrlModeActivated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onKillCamSimulationFinish (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onKillCamSimulationStart (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onPostMortemReload (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onPostMortemSwitched (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onRegisterFlashComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onRespawnBaseMoving (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._onUnregisterFlashComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._processCallout (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._processHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._reloadPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._setComponentsVisibility (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._setComponentsVisibilityWithFade (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._setupLayout (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._startBattleSession (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._stopBattleSession (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage._toggleGuiVisible (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.hideEverythingButTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.isGuiVisible (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.reload (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.restoreFromPrebattleHighlights (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.page.SharedPage.setComponentsVisibilityWithFade (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.page.SharedPage — INHERITS → gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.page — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Instance found in module global namespace)
- grinch.gui.Scaleform.daapi.view.battle.page — IMPORTS → grinch.gui.Scaleform.daapi.view.battle.battle_hints (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:40Z | runtime_introspection | Read-only REPL inventory: 156 symbols and 156 relationships.
