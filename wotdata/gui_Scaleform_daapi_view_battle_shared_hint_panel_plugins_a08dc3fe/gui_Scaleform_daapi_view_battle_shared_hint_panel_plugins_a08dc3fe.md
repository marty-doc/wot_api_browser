# gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:58Z
- Symbols: 503
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 106, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "ARENA_PERIOD", 
    "AccountSettings", 
    "BEFORE_START_BATTLE_PERIODS", 
    "BUSTLE_FEED_HINT_SECTION", 
    "BUSTLE_FEED_STATE", 
    "BigWorld", 
    "COMMANDER_CAM_HINT_SECTION", 
    "CROSSHAIR_VIEW_ID", 
    "CallbackDelayer", 
    "CommandMapping", 
    "CommanderCameraHintPlugin", 
    "ContainersListener", 
    "DEV_MAPS_HINT_SECTION", 
    "DeathCamHintPlugin", 
    "DevMapsHintPlugin", 
    "DynSquadHintPlugin", 
    "EVENT_BUS_SCOPE", 
    "EventsSubscriber", 
    "GUI_SETTINGS", 
    "GameEvent", 
    "HELP_SCREEN_HINT_SECTION", 
    "HINTS_LEFT", 
    "HelpHintContext", 
    "HelpPlugin", 
    "HintData", 
    "HintPanelPlugin", 
    "HintPriority", 
    "IBC_HINT_SECTION", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "IBoostersStateProvider", 
    "ILobbyContext", 
    "IMechanicStatesListenerLogic", 
    "IRadarListener", 
    "ISettingsCore", 
    "LAST_DISPLAY_DAY", 
    "LOG_DEBUG", 
    "LoadViewEvent", 
    "MAPBOX_HINT_SECTION", 
    "MapboxHelpPlugin", 
    "MapsTrainingHelpHintPlugin", 
    "NUM_BATTLES", 
    "PHASED_MECHANIC_STATE", 
    "PILLBOX_HINT_SECTION", 
    "PRBSettings", 
    "PRE_BATTLE_HINT_SECTION", 
    "PRE_BATTLE_ROLE_HINT_SECTION", 
    "PillboxHelpPlugin", 
    "PreBattleHintPlugin", 
    "QUEST_PROGRESS_HINT_SECTION", 
    "R", 
    "RADAR_HINT_SECTION", 
    "RECHARGEABLE_NITRO_MODE_HINT_SECTION", 
    "RECHARGEABLE_NITRO_STATE", 
    "REQ_CRITERIA", 
    "RESERVES_HINT_SECTION", 
    "ROCKET_ACCELERATION_MODE_HINT_SECTION", 
    "ROCKET_ACCELERATION_STATE", 
    "ROLE_TYPE", 
    "RadarHintPlugin", 
    "RoleHelpPlugin", 
    "SHELL_PARAMS_SWITCHER_HINT_SECTION", 
    "SIEGE_HINT_SECTION", 
    "STAGED_JET_BOOSTERS_MODE_HINT_SECTION", 
    "SiegeIndicatorHintPlugin", 
    "SkillActivatedHintPlugin", 
    "TARGET_DESIGNATOR_MODE_HINT_SECTION", 
    "TARGET_DESIGNATOR_STATE", 
    "TRAJECTORY_VIEW_HINT_SECTION", 
    "TURBO_SHAFT_ENGINE_MODE_HINT_SECTION", 
    "TWIN_GUN_HINT_SECTION", 
    "TrajectoryViewHintPlugin", 
    "VEHICLE_VIEW_STATE", 
    "VIEW_ALIAS", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKeys", 
    "VehicleMechanicPlugin", 
    "VehicleMechanicStatesUpdater", 
    "ViewEventType", 
    "ViewUpdatersCollection", 
    "WHEELED_DASH_MODE_HINT_SECTION", 
    "WHEELED_MODE_HINT_SECTION", 
    "_HINT_COOLDOWN", 
    "_HINT_MIN_VEHICLE_LEVEL", 
    "_HINT_TIMEOUT", 
    "_SIEGE_STATE", 
    "_TRAJECTORY_VIEW_HINT_CHECK_STATES", 
    "_TRAJECTORY_VIEW_HINT_POSITION", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "createPlugins", 
    "dependency", 
    "eventHandler", 
    "g_eventBus", 
    "getReadableKey", 
    "getVehicleDescrMechanics", 
    "getVehicleMechanicsComponents", 
    "getVirtualKey", 
    "hasVehicleDescrMechanic", 
    "logging", 
    "makeIntCompactDescrByID", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_GUI_TYPE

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_PERIOD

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "command", 
      "commandSectionItems"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ds", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "name", 
      "value", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "expectedCommand", 
      "expectedKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "newCommand", 
      "commandKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "oldCommand", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehIntCD", 
      "modules"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defaultDict", 
      "savedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.COMMANDER_CAM_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CROSSHAIR_VIEW_ID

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_CommanderCameraHintPlugin__canShow", 
    "_CommanderCameraHintPlugin__currPeriod", 
    "_CommanderCameraHintPlugin__displayHint", 
    "_CommanderCameraHintPlugin__handleShowBtnHint", 
    "_CommanderCameraHintPlugin__hideHint", 
    "_CommanderCameraHintPlugin__hintData", 
    "_CommanderCameraHintPlugin__onHintShow", 
    "_CommanderCameraHintPlugin__settings", 
    "_getHintDataByCMD", 
    "isSuitable", 
    "lobbyContext", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__displayHint

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__handleShowBtnHint

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__onHintShow

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._getHintDataByCMD

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DEV_MAPS_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_DeathCamHintPlugin__handleDeathFreeCamState", 
    "_DeathCamHintPlugin__hideHint", 
    "_DeathCamHintPlugin__showHint", 
    "_getHint", 
    "isSuitable", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__handleDeathFreeCamState

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__showHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_DynSquadHintPlugin__addHint", 
    "_DynSquadHintPlugin__areOtherIndicatorsShown", 
    "_DynSquadHintPlugin__canShowHint", 
    "_DynSquadHintPlugin__onDynSquadCreatedOrJoined", 
    "_DynSquadHintPlugin__onHintTimeOut", 
    "_DynSquadHintPlugin__onToggleVoipChannel", 
    "_DynSquadHintPlugin__onVehicleStateUpdated", 
    "_DynSquadHintPlugin__removeHint", 
    "_DynSquadHintPlugin__updateHint", 
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_HINT_TIMEOUT", 
    "_getHint", 
    "hide", 
    "isSuitable", 
    "sessionProvider", 
    "setPeriod", 
    "show", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__addHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__areOtherIndicatorsShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__canShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onDynSquadCreatedOrJoined

- Kind: method
- Signature: (self, isCreator, squadID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isCreator", 
      "squadID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onToggleVoipChannel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__removeHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__updateHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/dyn_squad_hint_plugin.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.GameEvent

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HELP_SCREEN_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HINTS_LEFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpHintContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMMANDER_CAMERA", 
    "DEV_MAPS", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MECHANICS", 
    "ROLE_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_HINT_TIMEOUT", 
    "_HelpPlugin__callbackDelayer", 
    "_HelpPlugin__handleLoadView", 
    "_HelpPlugin__hide", 
    "_HelpPlugin__hintContext", 
    "_HelpPlugin__hintPriority", 
    "_HelpPlugin__isActive", 
    "_HelpPlugin__isInDisplayPeriod", 
    "_HelpPlugin__isShown", 
    "_HelpPlugin__isVisible", 
    "_HelpPlugin__onBattleLoading", 
    "_HelpPlugin__onHintShown", 
    "_HelpPlugin__settingKey", 
    "_HelpPlugin__settingSectionName", 
    "_HelpPlugin__settings", 
    "_HelpPlugin__showHint", 
    "_getHint", 
    "_localeRes", 
    "_sessionProvider", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__handleLoadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__onHintShown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__showHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HintData(vKey, key, isKeyLong, messageLeft, messageRight, offsetX, offsetY, priority, reducedPanning, hintCtx, centeredMessage)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "centeredMessage", 
    "hintCtx", 
    "isKeyLong", 
    "key", 
    "messageLeft", 
    "messageRight", 
    "offsetX", 
    "offsetY", 
    "priority", 
    "reducedPanning", 
    "vKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HintData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HintData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.centeredMessage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.hintCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.isKeyLong

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.messageLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.messageRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.offsetX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.offsetY

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.reducedPanning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.vKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getHint", 
    "_haveHintsLeft", 
    "_shouldDelayHideTimeout", 
    "_updateBattleCounterOnUsed", 
    "_updateCounterOnBattle", 
    "_updateCounterOnStart", 
    "_updateCounterOnUsed", 
    "isSuitable", 
    "setPeriod", 
    "updateMapping"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._haveHintsLeft

- Kind: method
- Signature: (setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._shouldDelayHideTimeout

- Kind: method
- Signature: (activeHint, btnID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "activeHint", 
      "btnID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateBattleCounterOnUsed

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnBattle

- Kind: method
- Signature: (cls, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnStart

- Kind: method
- Signature: (setting, dayCoolDown, battleCoolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "setting", 
      "dayCoolDown", 
      "battleCoolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnUsed

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_COMMUNICATION", 
    "DEV_MAPS", 
    "DYN_SQUAD", 
    "HELP", 
    "MAPBOX", 
    "PILLBOX", 
    "QUESTS", 
    "RADAR", 
    "RESERVES", 
    "SIEGE", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBC_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "personalGoodies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "radarActivated", 
    "radarActivationFailed", 
    "radarInfoReceived", 
    "radarIsReady", 
    "reset", 
    "startTimeOut", 
    "timeOutDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarActivated

- Kind: method
- Signature: (self, radarRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarRadius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarActivationFailed

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarInfoReceived

- Kind: method
- Signature: (self, radarInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReady"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.startTimeOut

- Kind: method
- Signature: (self, timeLeft, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.timeOutDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.LAST_DISPLAY_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.LOG_DEBUG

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MAPBOX_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "isSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin._canDisplayCustomHelpHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.NUM_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PHASED_MECHANIC_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PHASED_MECHANIC_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PHASED_MECHANIC_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PILLBOX_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PRBSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HELP_IDX", 
    "HINT_BATTLES_COOLDOWN", 
    "HINT_DAY_COOLDOWN", 
    "QUEST_IDX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PRE_BATTLE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PRE_BATTLE_ROLE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_CMD", 
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_PillboxHelpPlugin__canShow", 
    "_PillboxHelpPlugin__onPostMortemSwitched", 
    "_PillboxHelpPlugin__onRespawnBaseMoving", 
    "_PillboxHelpPlugin__onVehicleControlling", 
    "_PillboxHelpPlugin__onVehicleStateUpdated", 
    "_getHint", 
    "_getViewUpdaters", 
    "_hide", 
    "_show", 
    "_updateHint", 
    "isSuitable", 
    "onStateObservation", 
    "sessionProvider", 
    "setPeriod", 
    "settingsCore", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__canShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onPostMortemSwitched

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1910, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._updateHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_PreBattleHintPlugin__battleComHintSettings", 
    "_PreBattleHintPlugin__callbackDelayer", 
    "_PreBattleHintPlugin__canDisplayBattleCommunicationHint", 
    "_PreBattleHintPlugin__canDisplayPersonalReservesActivationHint", 
    "_PreBattleHintPlugin__canDisplayQuestHint", 
    "_PreBattleHintPlugin__canDisplayVehicleHelpHint", 
    "_PreBattleHintPlugin__displayHint", 
    "_PreBattleHintPlugin__handleLoadView", 
    "_PreBattleHintPlugin__handlePressQuestBtn", 
    "_PreBattleHintPlugin__handleShowBtnHint", 
    "_PreBattleHintPlugin__hasVehicleHelpHint", 
    "_PreBattleHintPlugin__haveReqLevel", 
    "_PreBattleHintPlugin__helpHintSettings", 
    "_PreBattleHintPlugin__hintInQueue", 
    "_PreBattleHintPlugin__isActive", 
    "_PreBattleHintPlugin__isInDisplayPeriod", 
    "_PreBattleHintPlugin__onHintTimeCooldown", 
    "_PreBattleHintPlugin__onHintTimeOut", 
    "_PreBattleHintPlugin__onVehicleControlling", 
    "_PreBattleHintPlugin__questHintSettings", 
    "_PreBattleHintPlugin__reservesHintSettings", 
    "_PreBattleHintPlugin__updateHintCounterOnStart", 
    "_PreBattleHintPlugin__vehicleId", 
    "_canDisplayCustomHelpHint", 
    "_getHint", 
    "_makeHintData", 
    "isActive", 
    "isSuitable", 
    "lobbyContext", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint

- Kind: method
- Signature: (self, vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint

- Kind: method
- Signature: (self, hintType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hintType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint

- Kind: method
- Signature: (self, vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown

- Kind: method
- Signature: (self, lastHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lastHint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart

- Kind: method
- Signature: (self, section, vehicle, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "section", 
      "vehicle", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._makeHintData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resourceRoot", 
      "priority", 
      "hintCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.QUEST_PROGRESS_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RADAR_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_MODE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_STATES", 
    "DEPLETING", 
    "DEPLOYING", 
    "DISABLED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "PRIMED", 
    "READY", 
    "READY_STATES", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RESERVES_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_MODE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_RadarHintPlugin__areOtherIndicatorsShown", 
    "_RadarHintPlugin__clearRadarCooldown", 
    "_RadarHintPlugin__hideHint", 
    "_RadarHintPlugin__onHintTimeOut", 
    "_RadarHintPlugin__onPostMortemSwitched", 
    "_RadarHintPlugin__onVehicleStateUpdated", 
    "_RadarHintPlugin__showHint", 
    "_RadarHintPlugin__updateHint", 
    "_TIME_AFTER_RADAR_COOLDOWN", 
    "_getHint", 
    "_sessionProvider", 
    "_settingsCore", 
    "isSuitable", 
    "radarActivated", 
    "radarActivationFailed", 
    "reset", 
    "setPeriod", 
    "start", 
    "startTimeOut", 
    "stop", 
    "timeOutDone", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__areOtherIndicatorsShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__clearRadarCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onPostMortemSwitched

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__showHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__updateHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.radarActivated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.radarActivationFailed

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.startTimeOut

- Kind: method
- Signature: (self, timeLeft, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.timeOutDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__getIsObserver

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleLoadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleRoleToggleEvent

- Kind: method
- Signature: (isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__initSettings

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__showHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isAvailableInSettings

- Kind: method
- Signature: (cls, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isAvailableToShow

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin", 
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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SHELL_PARAMS_SWITCHER_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SIEGE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.STAGED_JET_BOOSTERS_MODE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_SiegeIndicatorHintPlugin__areOtherIndicatorsShown", 
    "_SiegeIndicatorHintPlugin__checkVehicleSuitability", 
    "_SiegeIndicatorHintPlugin__getSuitableSetting", 
    "_SiegeIndicatorHintPlugin__onHintTimeOut", 
    "_SiegeIndicatorHintPlugin__onHintUsed", 
    "_SiegeIndicatorHintPlugin__onPostMortemSwitched", 
    "_SiegeIndicatorHintPlugin__onRespawnBaseMoving", 
    "_SiegeIndicatorHintPlugin__onTryBustleFeedSwitch", 
    "_SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate", 
    "_SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate", 
    "_SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate", 
    "_SiegeIndicatorHintPlugin__onTryWheeledDashActivate", 
    "_SiegeIndicatorHintPlugin__onVehicleControlling", 
    "_SiegeIndicatorHintPlugin__onVehicleStateUpdated", 
    "_SiegeIndicatorHintPlugin__updateDestroyed", 
    "_SiegeIndicatorHintPlugin__updateHint", 
    "_getHint", 
    "isSuitable", 
    "sessionProvider", 
    "setPeriod", 
    "settingsCore", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__areOtherIndicatorsShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__checkVehicleSuitability

- Kind: method
- Signature: (self, vTypeDesc, isPillboxVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vTypeDesc", 
      "isPillboxVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__getSuitableSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onPostMortemSwitched

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryBustleFeedSwitch

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryWheeledDashActivate

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateDestroyed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_SkillActivatedHintPlugin__areOtherIndicatorsShown", 
    "_SkillActivatedHintPlugin__getSuitableSetting", 
    "_SkillActivatedHintPlugin__getTargetDesignatorCmp", 
    "_SkillActivatedHintPlugin__onHintTimeOut", 
    "_SkillActivatedHintPlugin__onHintUsed", 
    "_SkillActivatedHintPlugin__onPostMortemSwitched", 
    "_SkillActivatedHintPlugin__onRespawnBaseMoving", 
    "_SkillActivatedHintPlugin__onTryTargetDesignatorActivate", 
    "_SkillActivatedHintPlugin__onVehicleControlling", 
    "_SkillActivatedHintPlugin__onVehicleStateUpdated", 
    "_SkillActivatedHintPlugin__updateDestroyed", 
    "_SkillActivatedHintPlugin__updateHint", 
    "_getHint", 
    "isSuitable", 
    "sessionProvider", 
    "setPeriod", 
    "settingsCore", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__areOtherIndicatorsShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__getSuitableSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__getTargetDesignatorCmp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onHintUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onPostMortemSwitched

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onTryTargetDesignatorActivate

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__updateDestroyed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__updateHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 2004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TARGET_DESIGNATOR_MODE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TARGET_DESIGNATOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "PRE_BATTLE", 
    "READY"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TRAJECTORY_VIEW_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TURBO_SHAFT_ENGINE_MODE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TWIN_GUN_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_HINT_BATTLES_COOLDOWN", 
    "_HINT_DAY_COOLDOWN", 
    "_TrajectoryViewHintPlugin__addHint", 
    "_TrajectoryViewHintPlugin__callbackDelayer", 
    "_TrajectoryViewHintPlugin__isDeathZoneTimerDisplaying", 
    "_TrajectoryViewHintPlugin__isDestroyTimerDisplaying", 
    "_TrajectoryViewHintPlugin__isHintShown", 
    "_TrajectoryViewHintPlugin__isObserver", 
    "_TrajectoryViewHintPlugin__isSuitableVehicle", 
    "_TrajectoryViewHintPlugin__isThereAnyIndicators", 
    "_TrajectoryViewHintPlugin__onCrosshairViewChanged", 
    "_TrajectoryViewHintPlugin__onHintTimeOut", 
    "_TrajectoryViewHintPlugin__onStrategicCameraChanged", 
    "_TrajectoryViewHintPlugin__onVehicleStateUpdated", 
    "_TrajectoryViewHintPlugin__removeHint", 
    "_TrajectoryViewHintPlugin__settings", 
    "_TrajectoryViewHintPlugin__setup", 
    "_TrajectoryViewHintPlugin__wasDisplayed", 
    "_getHint", 
    "isSuitable", 
    "sessionProvider", 
    "setPeriod", 
    "start", 
    "stop", 
    "updateMapping"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__addHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__isThereAnyIndicators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onHintTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onStrategicCameraChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, stateValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "stateValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__removeHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__setup

- Kind: method
- Signature: (self, crosshairCtrl, vehicleCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crosshairCtrl", 
      "vehicleCtrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._getHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.isSuitable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.updateMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicKeys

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewUpdaters", 
    "fini", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 1666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_states_updater.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_states_updater.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.initialize

- Kind: method
- Signature: (self, updaters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updaters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.WHEELED_DASH_MODE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.WHEELED_MODE_HINT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._HINT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._HINT_MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._HINT_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._logger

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.createPlugins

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/plugins.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.getVehicleDescrMechanics

- Kind: function
- Signature: (vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleDescriptor"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.getVehicleMechanicsComponents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.getVirtualKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.hasVehicleDescrMechanic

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemTypeName", 
      "nationID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.viewitems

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
    "first_line": 272, 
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

- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__displayHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__handleShowBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._CommanderCameraHintPlugin__onHintShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin._getHintDataByCMD (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.CommanderCameraHintPlugin — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener.subscribeTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__handleDeathFreeCamState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._DeathCamHintPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DeathCamHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DevMapsHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__addHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__canShowHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onDynSquadCreatedOrJoined (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onToggleVoipChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__removeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._DynSquadHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.DynSquadHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpHintContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__handleLoadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__onBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__onHintShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._HelpPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.centeredMessage (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.hintCtx (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.isKeyLong (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.messageLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.messageRight (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.offsetX (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.offsetY (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.priority (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.reducedPanning (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData.vKey (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._haveHintsLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._shouldDelayHideTimeout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateBattleCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin._updateCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPanelPlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HintPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IBoostersStateProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarActivationFailed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarInfoReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.radarIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.startTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener.timeOutDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.IRadarListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapboxHelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.HelpPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.MapsTrainingHelpHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PHASED_MECHANIC_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PRBSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__canShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._PillboxHelpPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin._updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PillboxHelpPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayBattleCommunicationHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayPersonalReservesActivationHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayQuestHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__canDisplayVehicleHelpHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__displayHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleLoadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handlePressQuestBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__handleShowBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__hasVehicleHelpHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._PreBattleHintPlugin__updateHintCounterOnStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._canDisplayCustomHelpHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin._makeHintData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.PreBattleHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RECHARGEABLE_NITRO_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__clearRadarCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._RadarHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.radarActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.radarActivationFailed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.startTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.timeOutDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — INHERITS → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RadarHintPlugin — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__getIsObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleLoadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__handleRoleToggleEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__initSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._RoleHelpPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isAvailableInSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isAvailableToShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.RoleHelpPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__checkVehicleSuitability (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__getSuitableSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onHintUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryBustleFeedSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRechargeableNitroActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryRocketAccelerationActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryStagedJetBoostersActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onTryWheeledDashActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._SiegeIndicatorHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SiegeIndicatorHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__areOtherIndicatorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__getSuitableSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__getTargetDesignatorCmp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onHintUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onTryTargetDesignatorActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__updateDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._SkillActivatedHintPlugin__updateHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.SkillActivatedHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__addHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__isThereAnyIndicators (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onHintTimeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onStrategicCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__removeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._TrajectoryViewHintPlugin__setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.TrajectoryViewHintPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.VehicleMechanicStatesUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewEventType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins.ViewUpdatersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins._SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:58Z | runtime_introspection | Read-only REPL inventory: 503 symbols and 465 relationships.
