# gui.battle_control.controllers.repositories runtime API

- Module: gui.battle_control.controllers.repositories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:32Z
- Symbols: 261
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.repositories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 81, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "AutoShootControllerFactory", 
    "BATTLE_CTRL_ID", 
    "BattleSessionSetup", 
    "ClassicControllersRepository", 
    "ControllersRepositoryByBonuses", 
    "DefaultAppearanceCacheController", 
    "DynamicControllersLocator", 
    "EventAppearanceCacheController", 
    "EventControllerRepository", 
    "IArenaController", 
    "IDynamicControllersLocator", 
    "ISharedControllersLocator", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MapsTrainingAppearanceCacheController", 
    "MapsTrainingControllerRepository", 
    "PVEBaseControllerRepository", 
    "PrebattleHighlightsController", 
    "REUSABLE_BATTLE_CTRL_IDS", 
    "SharedControllersLocator", 
    "SharedControllersRepository", 
    "ShotsResultSoundController", 
    "StrongholdBattleSoundController", 
    "StrongholdControllerRepository", 
    "_ControllersLocator", 
    "_ControllersRepository", 
    "_EmptyRepository", 
    "_logger", 
    "absolute_import", 
    "aiming_sounds_ctrl", 
    "anonymizer_fakes_ctrl", 
    "arena_border_ctrl", 
    "arena_load_ctrl", 
    "avatar_stats_ctrl", 
    "battle_field_ctrl", 
    "battle_hints_ctrl", 
    "battle_notifier_ctrl", 
    "battle_spam_ctrl", 
    "callout_ctrl", 
    "chat_cmd_ctrl", 
    "commendations_messages_ctrl", 
    "consumables", 
    "deathzones_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "dog_tags_ctrl", 
    "drr_scale_ctrl", 
    "dyn_squad_functional", 
    "feedback_adaptor", 
    "game_messages_ctrl", 
    "game_restrictions_msgs_ctrl", 
    "getBattleCtrlName", 
    "guiType", 
    "hit_direction_ctrl", 
    "ingame_help_ctrl", 
    "interfaces", 
    "kill_cam_ctrl", 
    "logging", 
    "map_zones_ctrl", 
    "msgs_ctrl", 
    "period_ctrl", 
    "perk_ctrl", 
    "personal_efficiency_ctrl", 
    "points_of_interest_ctrl", 
    "prebattle_setups_ctrl", 
    "prefab_effects_availability_ctrl", 
    "quest_progress_ctrl", 
    "registerBattleControllerRepo", 
    "spectator_ctrl", 
    "spotting_indicators_ctrl", 
    "team_bases_ctrl", 
    "team_health_bar_ctrl", 
    "typing", 
    "vehicle_passenger", 
    "vehicle_state_ctrl", 
    "vehicles_tracking", 
    "view_points_ctrl", 
    "vse_hud_settings_ctrl", 
    "w2gt_ctrl"
  ]
}

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 193, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_control.controllers.repositories.AutoShootControllerFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AUTO_SHOOT_CONTROLLERS_MAP", 
    "createAutoShootController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.repositories.AutoShootControllerFactory.createAutoShootController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.AutoShootControllerFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.repositories.BattleSessionSetup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "arenaDP", 
    "arenaEntity", 
    "arenaVisitor", 
    "avatar", 
    "battleCtx", 
    "clear", 
    "gasAttackMgr", 
    "isReplayPlaying", 
    "isReplayRecording", 
    "registerArenaCtrl", 
    "registerViewComponentsCtrl", 
    "replayCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.arenaDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.arenaEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.battleCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.isReplayRecording

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.registerArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.BattleSessionSetup.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ClassicControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ClassicControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ClassicControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ClassicControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DefaultAppearanceCacheController__cacheVehicle", 
    "_addListeners", 
    "_appearanceCache", 
    "_cacheAllVehicles", 
    "_cachePlayerGroupVehicles", 
    "_onPlayerGroupsUpdated", 
    "_precache", 
    "_removeListeners", 
    "_setCacheAppearanceFunc", 
    "addVehicleInfo", 
    "arenaLoadCompleted", 
    "getAppearance", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "reloadAppearance", 
    "startControl", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
  ]
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle

- Kind: method
- Signature: (self, vId, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._cacheAllVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._cachePlayerGroupVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._onPlayerGroupsUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._precache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._setCacheAppearanceFunc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "oldStrCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "appearanceCache", 
    "battleField", 
    "battleHints", 
    "battleNotifier", 
    "commendationsMessagesController", 
    "deathScreen", 
    "debug", 
    "dogTags", 
    "dynSquads", 
    "gameNotifications", 
    "getControllerByID", 
    "maps", 
    "missions", 
    "overrideSettingsController", 
    "perks", 
    "playerGameModeData", 
    "pointsOfInterest", 
    "prebattleHighlightsController", 
    "prebattleSetup", 
    "progressTimer", 
    "progression", 
    "radar", 
    "repair", 
    "respawn", 
    "shotsResultSound", 
    "soundPlayers", 
    "spawn", 
    "teamBases", 
    "teamHealthBar", 
    "vehicleCount", 
    "vseHUDSettings", 
    "w2GTBattleController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersLocator", 
    "skeletons.gui.battle_session.IDynamicControllersLocator"
  ]
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.appearanceCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.battleField

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.battleHints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.battleNotifier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.commendationsMessagesController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.deathScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.debug

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.dogTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.dynSquads

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.gameNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.getControllerByID

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.maps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.overrideSettingsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.perks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.playerGameModeData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.pointsOfInterest

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.prebattleHighlightsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.prebattleSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.progressTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.radar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.repair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.respawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.shotsResultSound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.soundPlayers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.spawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.teamBases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.teamHealthBar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.vehicleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.vseHUDSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.DynamicControllersLocator.w2GTBattleController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.EventAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_addListeners", 
    "_removeListeners", 
    "_updateSpawnList", 
    "collectPrerequisitesForEventBattle", 
    "startControl", 
    "stopControl", 
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### gui.battle_control.controllers.repositories.EventAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.EventAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.EventAppearanceCacheController._updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spawnListData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Kind: method
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "typeDescriptor", 
      "outfit", 
      "spaceID", 
      "isTurretDetached", 
      "damageState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.EventAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.EventAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/event_appearance_cache_ctrl.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.EventAppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController", 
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

### gui.battle_control.controllers.repositories.EventControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### gui.battle_control.controllers.repositories.EventControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.EventControllerRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.IArenaController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getControllerID", 
    "getCtrlScope", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.repositories.IArenaController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.IArenaController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.IArenaController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.IArenaController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.IArenaController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.IArenaController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.IArenaController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.IArenaController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "appearanceCache", 
    "battleField", 
    "battleHints", 
    "battleNotifier", 
    "commendationsMessagesController", 
    "deathScreen", 
    "debug", 
    "dogTags", 
    "dynSquads", 
    "gameNotifications", 
    "getControllerByID", 
    "maps", 
    "missions", 
    "overrideSettingsController", 
    "pointsOfInterest", 
    "prebattleHighlightsController", 
    "prebattleSetup", 
    "progressTimer", 
    "progression", 
    "radar", 
    "repair", 
    "respawn", 
    "shotsResultSound", 
    "soundPlayers", 
    "spawn", 
    "teamBases", 
    "vehicleCount", 
    "vseHUDSettings", 
    "w2GTBattleController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.appearanceCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleField

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleHints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleNotifier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.commendationsMessagesController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.deathScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.debug

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.dogTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.dynSquads

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.gameNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.getControllerByID

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.maps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.overrideSettingsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.pointsOfInterest

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.prebattleHighlightsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.prebattleSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.progressTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.radar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.repair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.respawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.shotsResultSound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.soundPlayers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.spawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.teamBases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.vehicleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.vseHUDSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.w2GTBattleController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "aimingSounds", 
    "ammo", 
    "anonymizerFakesCtrl", 
    "areaMarker", 
    "arenaBorder", 
    "arenaLoad", 
    "arenaPeriod", 
    "armorFlashlight", 
    "autoShootCtrl", 
    "battleSpamCtrl", 
    "calloutCtrl", 
    "chatCommands", 
    "crosshair", 
    "deathzones", 
    "drrScale", 
    "equipments", 
    "feedback", 
    "hitDirection", 
    "ingameHelp", 
    "killCamCtrl", 
    "mapZones", 
    "messages", 
    "optionalDevices", 
    "personalEfficiencyCtrl", 
    "prebattleSetups", 
    "privateStats", 
    "questProgress", 
    "spectator", 
    "spottingIndicatorsCtrl", 
    "vehiclePassenger", 
    "vehicleState", 
    "vehiclesTracking", 
    "viewPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.aimingSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.ammo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.anonymizerFakesCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.areaMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaBorder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.armorFlashlight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.autoShootCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.battleSpamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.calloutCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.chatCommands

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.crosshair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.deathzones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.drrScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.equipments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.feedback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.hitDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.ingameHelp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.killCamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.mapZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.optionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.personalEfficiencyCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.prebattleSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.privateStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.questProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.spectator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.spottingIndicatorsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.vehiclePassenger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.vehiclesTracking

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.viewPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.LOG_DEBUG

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

### gui.battle_control.controllers.repositories.LOG_ERROR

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

### gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController"
  ]
}

### gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController", 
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

### gui.battle_control.controllers.repositories.MapsTrainingControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### gui.battle_control.controllers.repositories.MapsTrainingControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.MapsTrainingControllerRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PVEBaseControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

### gui.battle_control.controllers.repositories.PVEBaseControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PVEBaseControllerRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_PrebattleHighlightsController__end", 
    "_PrebattleHighlightsController__finishHighlights", 
    "_PrebattleHighlightsController__gameplayLogic", 
    "_PrebattleHighlightsController__isTooLateToStart", 
    "_PrebattleHighlightsController__lobbyCtx", 
    "_PrebattleHighlightsController__sessionProvider", 
    "_PrebattleHighlightsController__settingsCore", 
    "_PrebattleHighlightsController__skipPrebattleHighlights", 
    "_PrebattleHighlightsController__start", 
    "displayingHighlights", 
    "gameLogicObserver", 
    "getControllerID", 
    "getCtrlScope", 
    "getPBHSize", 
    "handleEscClose", 
    "invalidatePeriodInfo", 
    "meetsHistoricalCompliance", 
    "pbhWasShown", 
    "sequenceHandler", 
    "setWinnersStats", 
    "startControl", 
    "stopControl", 
    "vehicleAppearanceMover", 
    "vehiclesData", 
    "windowHandler", 
    "winnersStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__end

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__finishHighlights

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__isTooLateToStart

- Kind: method
- Signature: (self, period, sequenceLayerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "period", 
      "sequenceLayerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__skipPrebattleHighlights

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__start

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.displayingHighlights

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.gameLogicObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.getPBHSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.handleEscClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.meetsHistoricalCompliance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.pbhWasShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.sequenceHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.setWinnersStats

- Kind: method
- Signature: (self, winners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "winners"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.vehicleAppearanceMover

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.vehiclesData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.windowHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.winnersStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "aimingSounds", 
    "ammo", 
    "anonymizerFakesCtrl", 
    "areaMarker", 
    "arenaBorder", 
    "arenaLoad", 
    "arenaPeriod", 
    "armorFlashlight", 
    "autoShootCtrl", 
    "battleSpamCtrl", 
    "calloutCtrl", 
    "chatCommands", 
    "crosshair", 
    "deathzones", 
    "drrScale", 
    "equipments", 
    "feedback", 
    "hitDirection", 
    "ingameHelp", 
    "killCamCtrl", 
    "mapZones", 
    "messages", 
    "optionalDevices", 
    "personalEfficiencyCtrl", 
    "prebattleSetups", 
    "privateStats", 
    "questProgress", 
    "spectator", 
    "spottingIndicatorsCtrl", 
    "vehiclePassenger", 
    "vehicleState", 
    "vehiclesTracking", 
    "viewPoints"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersLocator", 
    "skeletons.gui.battle_session.ISharedControllersLocator"
  ]
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.aimingSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.ammo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.anonymizerFakesCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.areaMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.arenaBorder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.arenaLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.arenaPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.armorFlashlight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.autoShootCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.battleSpamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.calloutCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.chatCommands

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.crosshair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.deathzones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.drrScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.equipments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.feedback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.hitDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.ingameHelp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.killCamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.mapZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.optionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.personalEfficiencyCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.prebattleSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.privateStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.questProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.spectator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.spottingIndicatorsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.vehiclePassenger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.vehiclesTracking

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.viewPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController", 
    "getArenaBorderController", 
    "getChatCommandsController", 
    "getMessagesController", 
    "getOptionalDevicesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### gui.battle_control.controllers.repositories.SharedControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.SharedControllersRepository.getAreaMarkersController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.SharedControllersRepository.getArenaBorderController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.SharedControllersRepository.getChatCommandsController

- Kind: method
- Signature: (cls, setup, feedback, ammo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "setup", 
      "feedback", 
      "ammo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.SharedControllersRepository.getMessagesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.SharedControllersRepository.getOptionalDevicesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ENEMY_AND_CHASSIS_DAMAGED_BY_PROJECTILE", 
    "ENEMY_AND_GUN_DAMAGED_BY_PROJECTILE", 
    "ENEMY_DAMAGED_BY_DIRECT_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NOT_PIERCING", 
    "ENEMY_DAMAGED_BY_PROJECTILE", 
    "ENEMY_NOT_DAMAGED_AND_NOT_PIERCED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_NOT_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_RICOCHET", 
    "_ARMOR_SCREEN_FLAGS", 
    "_DEFAULT_EVENT_PREFIX", 
    "_FREQUENT_EVENT_PREFIX", 
    "_SHOT_RESULT_SOUND_PRIORITIES", 
    "_ShotsResultSoundController__invalidateCurrentVehicle", 
    "_ShotsResultSoundController__sessionProvider", 
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getControllerID", 
    "getVehicleHitResultSound", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "skeletons.gui.sounds.IShotsResultSoundController"
  ]
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestShotResultSound

- Kind: method
- Signature: (self, currBest, newSoundName, otherData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currBest", 
      "newSoundName", 
      "otherData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestSoundEventName

- Kind: method
- Signature: (self, bestSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bestSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController.getVehicleHitResultSound

- Kind: method
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enemyVehID", 
      "hitFlags", 
      "enemiesHitCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.StrongholdBattleSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

### gui.battle_control.controllers.repositories.StrongholdBattleSoundController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.StrongholdBattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.StrongholdBattleSoundController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.StrongholdBattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.StrongholdBattleSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.StrongholdBattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.StrongholdControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

### gui.battle_control.controllers.repositories.StrongholdControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories.StrongholdControllerRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._ControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_repository", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.repositories._ControllersLocator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersLocator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._ControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ctrls", 
    "addArenaController", 
    "addArenaViewController", 
    "addController", 
    "addViewController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

### gui.battle_control.controllers.repositories._ControllersRepository.addArenaController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._ControllersRepository.addArenaViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._ControllersRepository.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._ControllersRepository.addViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._ControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._ControllersRepository.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._ControllersRepository.getController

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._EmptyRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

### gui.battle_control.controllers.repositories._EmptyRepository.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._EmptyRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._EmptyRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._EmptyRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._EmptyRepository.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._EmptyRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._EmptyRepository.getController

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.repositories._EmptyRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories._logger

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

### gui.battle_control.controllers.repositories.getBattleCtrlName

- Kind: function
- Signature: (ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.repositories.guiType

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.repositories.registerBattleControllerRepo

- Kind: function
- Signature: (guiType, repoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "repoCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 241, 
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

- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_control.controllers.repositories.AutoShootControllerFactory — DECLARES_METHOD → gui.battle_control.controllers.repositories.AutoShootControllerFactory.createAutoShootController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.AutoShootControllerFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_METHOD → gui.battle_control.controllers.repositories.BattleSessionSetup.clear (Runtime class dictionary)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_METHOD → gui.battle_control.controllers.repositories.BattleSessionSetup.registerArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_METHOD → gui.battle_control.controllers.repositories.BattleSessionSetup.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.BattleSessionSetup.arenaDP (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.BattleSessionSetup.arenaEntity (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.BattleSessionSetup.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.BattleSessionSetup.battleCtx (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.BattleSessionSetup.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.BattleSessionSetup.isReplayRecording (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ClassicControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ClassicControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.ClassicControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ClassicControllersRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses — DECLARES_METHOD → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._cacheAllVehicles (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._cachePlayerGroupVehicles (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._onPlayerGroupsUpdated (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._precache (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._setCacheAppearanceFunc (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController — INHERITS → gui.battle_control.arena_info.interfaces.IAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_METHOD → gui.battle_control.controllers.repositories.DynamicControllersLocator.getControllerByID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.appearanceCache (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.battleField (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.battleHints (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.battleNotifier (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.commendationsMessagesController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.deathScreen (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.debug (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.dogTags (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.dynSquads (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.gameNotifications (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.maps (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.missions (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.overrideSettingsController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.perks (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.playerGameModeData (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.pointsOfInterest (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.prebattleHighlightsController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.prebattleSetup (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.progressTimer (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.progression (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.radar (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.repair (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.respawn (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.shotsResultSound (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.soundPlayers (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.spawn (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.teamBases (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.teamHealthBar (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.vehicleCount (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.vseHUDSettings (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.DynamicControllersLocator.w2GTBattleController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — INHERITS → gui.battle_control.controllers.repositories._ControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.repositories.DynamicControllersLocator — INHERITS → skeletons.gui.battle_session.IDynamicControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.EventAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.EventControllerRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.EventControllerRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- gui.battle_control.controllers.repositories.IArenaController — DECLARES_METHOD → gui.battle_control.controllers.repositories.IArenaController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IArenaController — DECLARES_METHOD → gui.battle_control.controllers.repositories.IArenaController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IArenaController — DECLARES_METHOD → gui.battle_control.controllers.repositories.IArenaController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IArenaController — DECLARES_METHOD → gui.battle_control.controllers.repositories.IArenaController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IArenaController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_METHOD → gui.battle_control.controllers.repositories.IDynamicControllersLocator.getControllerByID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.appearanceCache (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleField (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleHints (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleNotifier (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.commendationsMessagesController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.deathScreen (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.debug (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.dogTags (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.dynSquads (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.gameNotifications (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.maps (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.missions (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.overrideSettingsController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.pointsOfInterest (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.prebattleHighlightsController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.prebattleSetup (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.progressTimer (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.progression (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.radar (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.repair (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.respawn (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.shotsResultSound (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.soundPlayers (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.spawn (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.teamBases (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.vehicleCount (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.vseHUDSettings (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.IDynamicControllersLocator.w2GTBattleController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.aimingSounds (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.ammo (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.anonymizerFakesCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.areaMarker (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaBorder (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaLoad (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaPeriod (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.armorFlashlight (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.autoShootCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.battleSpamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.calloutCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.chatCommands (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.crosshair (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.deathzones (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.drrScale (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.equipments (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.feedback (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.hitDirection (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.ingameHelp (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.killCamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.mapZones (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.messages (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.optionalDevices (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.personalEfficiencyCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.prebattleSetups (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.privateStats (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.questProgress (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.spectator (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.spottingIndicatorsCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.vehiclePassenger (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.vehicleState (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.vehiclesTracking (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.ISharedControllersLocator.viewPoints (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.MapsTrainingControllerRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.MapsTrainingControllerRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.MapsTrainingControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- gui.battle_control.controllers.repositories.PVEBaseControllerRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.PVEBaseControllerRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PVEBaseControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__end (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__finishHighlights (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__isTooLateToStart (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__skipPrebattleHighlights (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__start (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController.getPBHSize (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController.handleEscClose (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController.setWinnersStats (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_METHOD → gui.battle_control.controllers.repositories.PrebattleHighlightsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.displayingHighlights (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.gameLogicObserver (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.meetsHistoricalCompliance (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.pbhWasShown (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.sequenceHandler (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.vehicleAppearanceMover (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.vehiclesData (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.windowHandler (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.PrebattleHighlightsController.winnersStats (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.aimingSounds (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.ammo (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.anonymizerFakesCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.areaMarker (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.arenaBorder (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.arenaLoad (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.arenaPeriod (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.armorFlashlight (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.autoShootCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.battleSpamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.calloutCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.chatCommands (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.crosshair (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.deathzones (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.drrScale (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.equipments (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.feedback (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.hitDirection (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.ingameHelp (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.killCamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.mapZones (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.messages (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.optionalDevices (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.personalEfficiencyCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.prebattleSetups (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.privateStats (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.questProgress (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.spectator (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.spottingIndicatorsCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.vehiclePassenger (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.vehicleState (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.vehiclesTracking (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.repositories.SharedControllersLocator.viewPoints (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator — INHERITS → gui.battle_control.controllers.repositories._ControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.repositories.SharedControllersLocator — INHERITS → skeletons.gui.battle_session.ISharedControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.SharedControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.ShotsResultSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.ShotsResultSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController — INHERITS → skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.StrongholdBattleSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.StrongholdBattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- gui.battle_control.controllers.repositories.StrongholdBattleSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.StrongholdBattleSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.StrongholdBattleSoundController — DECLARES_METHOD → gui.battle_control.controllers.repositories.StrongholdBattleSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.StrongholdBattleSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.StrongholdControllerRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories.StrongholdControllerRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.StrongholdControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories._ControllersLocator — DECLARES_METHOD → gui.battle_control.controllers.repositories._ControllersLocator.destroy (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersLocator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._ControllersRepository.addArenaController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._ControllersRepository.addArenaViewController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._ControllersRepository.addController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._ControllersRepository.addViewController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._ControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._ControllersRepository.destroy (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._ControllersRepository.getController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository — INHERITS → gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories._EmptyRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._EmptyRepository.addController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._EmptyRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._EmptyRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories._EmptyRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._EmptyRepository.destroy (Runtime class dictionary)
- gui.battle_control.controllers.repositories._EmptyRepository — DECLARES_METHOD → gui.battle_control.controllers.repositories._EmptyRepository.getController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._EmptyRepository — INHERITS → gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.aiming_sounds_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.anonymizer_fakes_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.arena_border_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.arena_load_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.avatar_stats_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.battle_notifier_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.callout_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.chat_cmd_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.commendations_messages_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.consumables (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.deathzones_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.dog_tags_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.drr_scale_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.dyn_squad_functional (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.feedback_adaptor (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.game_messages_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.game_restrictions_msgs_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.hit_direction_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.ingame_help_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.interfaces (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.kill_cam_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.map_zones_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.msgs_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.period_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.personal_efficiency_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.points_of_interest_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.prebattle_setups_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.prefab_effects_availability_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.quest_progress.quest_progress_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.spam_protection.battle_spam_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.spectator_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.spotting_indicators_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.team_health_bar_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.vehicle_passenger (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.vehicle_state_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.vehicles_tracking (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.view_points_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.w2gt.w2gt_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.repositories — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:32Z | runtime_introspection | Read-only REPL inventory: 261 symbols and 303 relationships.
