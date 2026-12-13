# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:38Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BATTLE_VIEW_ALIASES", 
    "BattleGUIKeyHandler", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "ClassicDynAliases", 
    "CommandMapping", 
    "ComponentsConfig", 
    "DynamicAliases", 
    "EPIC_CONSTS", 
    "EVENT_BUS_SCOPE", 
    "EpicBattleSoundController", 
    "FRONTLINE_BATTLE_CLASSIC_CONFIG", 
    "FRONTLINE_BATTLE_VIEW_ALIASES", 
    "FrontlineBattlePage", 
    "FrontlineBattlePageMeta", 
    "FrontlineCrosshairPanelContainer", 
    "FrontlineDroneMusicPlayer", 
    "FrontlineFinishSoundPlayer", 
    "FrontlineMarkersManager", 
    "KillCamMarkersManager", 
    "PageStates", 
    "StartCountdownSoundPlayer", 
    "VehicleMechanicKeys", 
    "_ENABLE_CONTROL_MODE", 
    "_FRONTLINE_BATTLE_CLASSICS_COMPONENTS", 
    "_FRONTLINE_BATTLE_EXTENDED_COMPONENTS", 
    "_FRONTLINE_EXTERNAL_COMPONENTS", 
    "_FrontlineBattleComponentsConfig", 
    "_GAME_UI", 
    "_NEVER_HIDE", 
    "_PAGE_STATE_TO_CONTROL_PARAMS", 
    "_POSTMORTEM_UI", 
    "_SPECTATOR_UI", 
    "_STATE_TO_UI", 
    "absolute_import", 
    "events", 
    "hasVehicleDescrMechanic"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BATTLE_VIEW_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 133, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BattleGUIKeyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleEscKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BattleGUIKeyHandler.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BattleGUIKeyHandler"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ClassicDynAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DRONE_MUSIC_PLAYER", 
    "FINISH_SOUND_PLAYER", 
    "PREBATTLE_TIMER_SOUND_PLAYER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig._ComponentsConfig__doAdd

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig.getViewsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig.overrideViews

- Kind: method
- Signature: (self, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.DynamicAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EPIC_DRONE_MUSIC_PLAYER", 
    "EPIC_FINISH_SOUND_PLAYER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EPIC_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EpicBattleSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "playSoundNotification"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EpicBattleSoundController.playSoundNotification

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EpicBattleSoundController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FRONTLINE_BATTLE_CLASSIC_CONFIG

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
  "class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page._FrontlineBattleComponentsConfig"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FRONTLINE_BATTLE_VIEW_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "FRONTLINE_BATTLE_TANK_CAROUSEL", 
    "FRONTLINE_CAROUSEL_FILTER_POPOVER", 
    "FRONTLINE_DEPLOYMENT_MAP", 
    "FRONTLINE_INGAME_RANK", 
    "FRONTLINE_MISSIONS_PANEL", 
    "FRONTLINE_MODIFICATION_PANEL", 
    "FRONTLINE_OVERVIEW_MAP_SCREEN", 
    "FRONTLINE_PLATOON_PANEL", 
    "FRONTLINE_RECOVERY_PANEL", 
    "FRONTLINE_REINFORCEMENT_PANEL", 
    "FRONTLINE_RESPAWN_AMMUNITION_PANEL", 
    "FRONTLINE_RESPAWN_VIEW", 
    "FRONTLINE_SCORE_PANEL", 
    "FRONTLINE_UPGRADE_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_FrontlineBattlePage__arena_onPeriodChange", 
    "_FrontlineBattlePage__checkOverviewMap", 
    "_FrontlineBattlePage__checkRadialMenu", 
    "_FrontlineBattlePage__onPostmortemDisable", 
    "_FrontlineBattlePage__onRespawnVisibility", 
    "_FrontlineBattlePage__onRoundFinished", 
    "_FrontlineBattlePage__onSpectatorModeChanged", 
    "_dispose", 
    "_handleGUIToggled", 
    "_handleToggleFullStats", 
    "_handleToggleOverviewMap", 
    "_invalidateState", 
    "_onAvatarCtrlModeChanged", 
    "_onBattleLoadingFinish", 
    "_onBattleLoadingStart", 
    "_onPostMortemReload", 
    "_onPostMortemSwitched", 
    "_populate", 
    "_startBattleSession", 
    "_stopBattleSession", 
    "_swapVisibleStates", 
    "_toggleFullStats", 
    "_toggleOverviewMap", 
    "_toggleRadialMenu", 
    "handleEscKey", 
    "onDeactivateRadialMenu"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattlePageMeta.FrontlineBattlePageMeta", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__arena_onPeriodChange

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__checkOverviewMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__checkRadialMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__onPostmortemDisable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__onRespawnVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__onRoundFinished

- Kind: method
- Signature: (self, winningTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__onSpectatorModeChanged

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._handleGUIToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._handleToggleFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._handleToggleOverviewMap

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._invalidateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onAvatarCtrlModeChanged

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onBattleLoadingStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onPostMortemReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._startBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._stopBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._swapVisibleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._toggleFullStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._toggleOverviewMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._toggleRadialMenu

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage.onDeactivateRadialMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setSelectReservesAvailableS", 
    "as_setVehPostProgressionEnabledS", 
    "onDeactivateRadialMenu"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta.as_setSelectReservesAvailableS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta.as_setVehPostProgressionEnabledS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta.onDeactivateRadialMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineCrosshairPanelContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineCrosshairPanelContainer._getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineCrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FrontlineDroneMusicPlayer__setEpicMusicState", 
    "_SETTING_TO_CONDITION_MAPPING", 
    "_validateConditions", 
    "detachedFromCtrl", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated", 
    "setTeamBaseCaptured"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer._FrontlineDroneMusicPlayer__setEpicMusicState

- Kind: method
- Signature: (self, stateGroup, currentSeverity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer._validateConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.onRespawnVisibilityChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.setTeamBaseCaptured

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FrontlineFinishSoundPlayer__onEpicRoundFinished", 
    "_checkTimeCondition", 
    "_playSoundNotification", 
    "addCapturedTeamBase", 
    "detachedFromCtrl", 
    "setTeamBaseCaptured", 
    "updateDeadVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer._FrontlineFinishSoundPlayer__onEpicRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer._checkTimeCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer._playSoundNotification

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer.addCapturedTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer.setTeamBaseCaptured

- Kind: method
- Signature: (self, clientID, playerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FrontlineMarkersManager__onRespawnScreenVisibilityChanged", 
    "_setupPlugins", 
    "sessionProvider", 
    "stopPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager._FrontlineMarkersManager__onRespawnScreenVisibilityChanged

- Kind: method
- Signature: (self, isRespawnScreenVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.KillCamMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.KillCamMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.KillCamMarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.PageStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COUNTDOWN", 
    "GAME", 
    "GAME_OVER", 
    "LOADING", 
    "NONE", 
    "OVERVIEWMAP", 
    "RADIAL", 
    "RESPAWN", 
    "SPECTATOR_DEATHCAM", 
    "SPECTATOR_FOLLOW", 
    "SPECTATOR_FREE", 
    "TABSCREEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page._FRONTLINE_BATTLE_CLASSICS_COMPONENTS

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
  "class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page._FrontlineBattleComponentsConfig"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page._FRONTLINE_BATTLE_EXTENDED_COMPONENTS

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page._FrontlineBattleComponentsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BattleGUIKeyHandler — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.BattleGUIKeyHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.ALL (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.getIterator (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.hasKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER.hasValue (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ClassicDynAliases — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig._ComponentsConfig__doAdd (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig.getConfig (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig.getViewsConfig (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig.overrideViews (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.ComponentsConfig — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.DynamicAliases — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EPIC_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EpicBattleSoundController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EpicBattleSoundController.playSoundNotification (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.EpicBattleSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FRONTLINE_BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta.as_setSelectReservesAvailableS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta.as_setVehPostProgressionEnabledS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta.onDeactivateRadialMenu (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePageMeta — INHERITS → gui.Scaleform.daapi.view.battle.classic.page.ClassicPage (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__arena_onPeriodChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__checkOverviewMap (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__checkRadialMenu (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__onPostmortemDisable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__onRespawnVisibility (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__onRoundFinished (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._FrontlineBattlePage__onSpectatorModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._handleGUIToggled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._handleToggleFullStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._handleToggleOverviewMap (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._invalidateState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onAvatarCtrlModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onBattleLoadingFinish (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onBattleLoadingStart (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onPostMortemReload (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._onPostMortemSwitched (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._startBattleSession (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._stopBattleSession (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._swapVisibleStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._toggleFullStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._toggleOverviewMap (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage._toggleRadialMenu (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage.handleEscKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage.onDeactivateRadialMenu (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattlePageMeta.FrontlineBattlePageMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineBattlePage — INHERITS → gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineCrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineCrosshairPanelContainer._getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineCrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer._FrontlineDroneMusicPlayer__setEpicMusicState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer._validateConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.detachedFromCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer.setTeamBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineDroneMusicPlayer — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer._FrontlineFinishSoundPlayer__onEpicRoundFinished (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer._checkTimeCondition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer._playSoundNotification (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer.addCapturedTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer.detachedFromCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer.setTeamBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer.updateDeadVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — INHERITS → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineFinishSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager._FrontlineMarkersManager__onRespawnScreenVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager._setupPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager.stopPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.FrontlineMarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.KillCamMarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.KillCamMarkersManager._setupPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.KillCamMarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.PageStates — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer.setCountdown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.StartCountdownSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page._FrontlineBattleComponentsConfig — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page — EXPOSES_RUNTIME_INSTANCE → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page._FrontlineBattleComponentsConfig (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page — IMPORTS → CommandMapping (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_page — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:53Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 95 relationships.
