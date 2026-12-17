# gui.Scaleform.daapi.view.battle.classic.page runtime API

- Module: gui.Scaleform.daapi.view.battle.classic.page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:33Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.classic.page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BATTLE_HINTS_CONFIG", 
    "BATTLE_VIEW_ALIASES", 
    "COMMON_CLASSIC_CONFIG", 
    "CONST_CONTAINER", 
    "CTRL_MODE_NAME", 
    "ClassicComponentsConfig", 
    "ClassicPage", 
    "ComponentsConfig", 
    "DynamicAliases", 
    "EXTENDED_CLASSIC_CONFIG", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SharedPage", 
    "StartCountdownSoundPlayer", 
    "TabsAliases", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "drone_music_player", 
    "finish_sound_player", 
    "hasVehicleDescrMechanic"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.page.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.classic.page.BATTLE_CTRL_ID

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

### gui.Scaleform.daapi.view.battle.classic.page.BATTLE_HINTS_CONFIG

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

### gui.Scaleform.daapi.view.battle.classic.page.BATTLE_VIEW_ALIASES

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

### gui.Scaleform.daapi.view.battle.classic.page.COMMON_CLASSIC_CONFIG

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

### gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER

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

### gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER", 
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

### gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER", 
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

### gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER", 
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

### gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER", 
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

### gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER", 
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

### gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER", 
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

### gui.Scaleform.daapi.view.battle.classic.page.CTRL_MODE_NAME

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

### gui.Scaleform.daapi.view.battle.classic.page.ClassicComponentsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_ClassicPage__hideDamageLogPanel", 
    "_changeCtrlMode", 
    "_getComponentsVideoModeSwitching", 
    "_handleBattleNotifierVisibility", 
    "_handleGUIToggled", 
    "_handleHelpEvent", 
    "_handleRadialMenuCmd", 
    "_handleToggleFullStats", 
    "_handleToggleFullStatsPersonalReserves", 
    "_handleToggleFullStatsQuestProgress", 
    "_hasCalloutPanel", 
    "_onBattleLoadingFinish", 
    "_onBattleLoadingStart", 
    "_onKillCamSimulationFinish", 
    "_onKillCamSimulationStart", 
    "_onPostMortemSwitched", 
    "_onRespawnBaseMoving", 
    "_processCallout", 
    "_processHint", 
    "_switchToPostmortem", 
    "_toggleFullStats", 
    "_toggleRadialMenu"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._ClassicPage__hideDamageLogPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._getComponentsVideoModeSwitching

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleBattleNotifierVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleGUIToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleHelpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleRadialMenuCmd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleToggleFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleToggleFullStatsPersonalReserves

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleToggleFullStatsQuestProgress

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._hasCalloutPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onBattleLoadingStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onKillCamSimulationFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onKillCamSimulationStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._processCallout

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needShow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._processHint

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needShow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._switchToPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._toggleFullStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._toggleRadialMenu

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isShown", 
      "allowAction"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/page.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig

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

### gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig._ComponentsConfig__doAdd

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig", 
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

### gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig", 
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

### gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig.getViewsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig", 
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

### gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig.overrideViews

- Kind: method
- Signature: (self, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig", 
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

### gui.Scaleform.daapi.view.battle.classic.page.DynamicAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DRONE_MUSIC_PLAYER", 
    "FINISH_SOUND_PLAYER", 
    "PREBATTLE_TIMER_SOUND_PLAYER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.page.EXTENDED_CLASSIC_CONFIG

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

### gui.Scaleform.daapi.view.battle.classic.page.LOG_DEBUG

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

### gui.Scaleform.daapi.view.battle.classic.page.LOG_ERROR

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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage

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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__destroyTimersListener

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleCalloutDisplayEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleDeathCamHiddenEvent

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleHideBtnHint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleHideCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleHideExternals

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleLobbyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleShowBtnHint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleShowCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleShowExternals

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__isOptionalComponentVisible

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__onKillCamStateChanged

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__onSettingsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__setArtyShotIndicatorFlag

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__toggleDebugPiercingPanel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._addDefaultHitDirectionController

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._canShowPostmortemTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._dispose

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleGUIToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleHelpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleRadialMenuCmd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleToggleFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleToggleFullStatsPersonalReserves

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleToggleFullStatsQuestProgress

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._hasBattleMessenger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onAvatarCtrlModeChanged

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onBattleLoadingStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onDestroyTimerFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onDestroyTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onKillCamCtrlModeActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onKillCamSimulationFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onKillCamSimulationStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onPostMortemReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._populate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._processCallout

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._processHint

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._reloadPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._setComponentsVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._setComponentsVisibilityWithFade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._setupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._startBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._stopBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._switchToPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage._toggleGuiVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage.hideEverythingButTimer

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage.isGuiVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage.restoreFromPrebattleHighlights

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.SharedPage.setComponentsVisibilityWithFade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.SharedPage", 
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

### gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StartCountdownSoundPlayer__checkNotReplay", 
    "_StartCountdownSoundPlayer__playSound", 
    "_StartCountdownSoundPlayer__updateSound", 
    "setCountdown"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/start_countdown_sound_player.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/start_countdown_sound_player.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/start_countdown_sound_player.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/start_countdown_sound_player.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.page.TabsAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOOSTERS", 
    "QUESTS_PROGRESS", 
    "STATS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.page.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.page.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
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

- gui.Scaleform.daapi.view.battle.classic.page.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicComponentsConfig — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._ClassicPage__hideDamageLogPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._changeCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._getComponentsVideoModeSwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleBattleNotifierVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleGUIToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleHelpEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleRadialMenuCmd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleToggleFullStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleToggleFullStatsPersonalReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._handleToggleFullStatsQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._hasCalloutPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onBattleLoadingFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onBattleLoadingStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onKillCamSimulationFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onKillCamSimulationStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._processCallout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._processHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._toggleFullStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage._toggleRadialMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ClassicPage — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.SharedPage (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig._ComponentsConfig__doAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig.getViewsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig.overrideViews (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.ComponentsConfig — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.DynamicAliases — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__destroyTimersListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleCalloutDisplayEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleDeathCamHiddenEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleHideBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleHideCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleHideExternals (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleLobbyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleShowBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleShowCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__handleShowExternals (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__isOptionalComponentVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__onKillCamStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__onSettingsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__setArtyShotIndicatorFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._SharedPage__toggleDebugPiercingPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._addDefaultHitDirectionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._canShowPostmortemTips (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._changeCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleGUIToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleHelpEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleRadialMenuCmd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleToggleFullStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleToggleFullStatsPersonalReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._handleToggleFullStatsQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._hasBattleMessenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onAvatarCtrlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onBattleLoadingFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onBattleLoadingStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onDestroyTimerFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onDestroyTimerStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onKillCamCtrlModeActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onKillCamSimulationFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onKillCamSimulationStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onPostMortemReload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._processCallout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._processHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._reloadPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._setComponentsVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._setupLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._startBattleSession (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._stopBattleSession (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage._toggleGuiVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage.hideEverythingButTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage.isGuiVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage.reload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage.restoreFromPrebattleHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.SharedPage.setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.SharedPage — INHERITS → gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.StartCountdownSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.TabsAliases — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.page — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.classic.page — IMPORTS → gui.Scaleform.daapi.view.battle.shared.drone_music_player (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.page — IMPORTS → gui.Scaleform.daapi.view.battle.shared.finish_sound_player (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:33Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 113 relationships.
