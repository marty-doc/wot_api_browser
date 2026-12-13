# gui.battle_hints.battle_hints_overlap_controller runtime API

- Module: gui.battle_hints.battle_hints_overlap_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:19Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### gui.battle_hints.battle_hints_overlap_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_VIEW_ALIASES", 
    "BattleHintsOverlapController", 
    "Enum", 
    "HintScope", 
    "IAppLoader", 
    "IBattleHintsOverlapController", 
    "IBattleSessionProvider", 
    "NEWBIE_SETTINGS", 
    "OVERLAP_SETTINGS", 
    "SharedPage", 
    "WindowLayer", 
    "_logger", 
    "addSettings", 
    "dependency", 
    "g_playerEvents", 
    "getLogger", 
    "typing"
  ]
}

### gui.battle_hints.battle_hints_overlap_controller.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_hints.battle_hints_overlap_controller.BATTLE_VIEW_ALIASES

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

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_appLoader", 
    "_clear", 
    "_getBattlePageView", 
    "_onEmptyHintsQueue", 
    "_onHintShown", 
    "_sessionProvider", 
    "fini", 
    "hintHidden", 
    "hintShown"
  ], 
  "bases": [
    "skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
  ]
}

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._getBattlePageView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._onEmptyHintsQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._onHintShown

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.hintHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.hintShown

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_hints.battle_hints_overlap_controller.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.Enum"
}

### gui.battle_hints.battle_hints_overlap_controller.HintScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LOCAL_STORY", 
    "NEWBIE", 
    "STORY_MODE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IAppLoader"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "fini", 
    "hintHidden", 
    "hintShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintShown

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__destroyTimersListener

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleCalloutDisplayEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleDeathCamHiddenEvent

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideBtnHint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideExternals

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleLobbyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowBtnHint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowExternals

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__isOptionalComponentVisible

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onKillCamStateChanged

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onSettingsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__setArtyShotIndicatorFlag

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__toggleDebugPiercingPanel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._addDefaultHitDirectionController

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._canShowPostmortemTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._dispose

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleGUIToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleHelpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleRadialMenuCmd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStatsPersonalReserves

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStatsQuestProgress

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._hasBattleMessenger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onAvatarCtrlModeChanged

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onBattleLoadingStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onDestroyTimerFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onDestroyTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamCtrlModeActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamSimulationFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamSimulationStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onPostMortemReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._populate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._processCallout

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._processHint

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._reloadPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._setComponentsVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._setComponentsVisibilityWithFade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._setupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._startBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._stopBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._switchToPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage._toggleGuiVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.hideEverythingButTimer

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.isGuiVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.restoreFromPrebattleHighlights

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.SharedPage.setComponentsVisibilityWithFade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_hints.battle_hints_overlap_controller.SharedPage"
}

### gui.battle_hints.battle_hints_overlap_controller.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.battle_hints.battle_hints_overlap_controller._logger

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

### gui.battle_hints.battle_hints_overlap_controller.addSettings

- Kind: function
- Signature: (arenaBonusType, hintScope, views)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_hints.battle_hints_overlap_controller.g_playerEvents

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

### gui.battle_hints.battle_hints_overlap_controller.getLogger

- Kind: function
- Signature: (name=)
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

- gui.battle_hints.battle_hints_overlap_controller.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._clear (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._getBattlePageView (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._onEmptyHintsQueue (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController._onHintShown (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.fini (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.hintHidden (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController.hintShown (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.BattleHintsOverlapController — INHERITS → skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.Enum — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.Enum._convert (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.HintScope — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.HintScope — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.attachCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.changeSpace (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.createBattle (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.createLobby (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.detachCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.fini (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getApp (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.handleKey (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.init (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.showLobby (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IAppLoader.syncCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.fini (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintHidden (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintShown (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_hints.battle_hints_overlap_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__destroyTimersListener (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleBattleLoading (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleCalloutDisplayEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleDeathCamHiddenEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideBtnHint (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleHideExternals (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleLobbyEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowBtnHint (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowCursor (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__handleShowExternals (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__isOptionalComponentVisible (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onCrosshairViewChanged (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onKillCamStateChanged (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onSettingsChanged (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__onSettingsReady (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__setArtyShotIndicatorFlag (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._SharedPage__toggleDebugPiercingPanel (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._addDefaultHitDirectionController (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._canShowPostmortemTips (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._changeCtrlMode (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._dispose (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleGUIToggled (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleHelpEvent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleRadialMenuCmd (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStats (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStatsPersonalReserves (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._handleToggleFullStatsQuestProgress (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._hasBattleMessenger (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onAvatarCtrlModeChanged (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onBattleLoadingFinish (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onBattleLoadingStart (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onDestroyTimerFinish (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onDestroyTimerStart (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamCtrlModeActivated (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamSimulationFinish (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onKillCamSimulationStart (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onPostMortemReload (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onPostMortemSwitched (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onRegisterFlashComponent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onRespawnBaseMoving (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._onUnregisterFlashComponent (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._populate (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._processCallout (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._processHint (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._reloadPostmortem (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._setComponentsVisibility (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._setupLayout (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._startBattleSession (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._stopBattleSession (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._switchToPostmortem (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage._toggleGuiVisible (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage.hideEverythingButTimer (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage.isGuiVisible (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage.reload (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage.restoreFromPrebattleHighlights (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — DECLARES_METHOD → gui.battle_hints.battle_hints_overlap_controller.SharedPage.setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.battle_hints.battle_hints_overlap_controller.SharedPage — INHERITS → gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_hints.battle_hints_overlap_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_hints.battle_hints_overlap_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_hints.battle_hints_overlap_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_hints.battle_hints_overlap_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:19Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 138 relationships.
