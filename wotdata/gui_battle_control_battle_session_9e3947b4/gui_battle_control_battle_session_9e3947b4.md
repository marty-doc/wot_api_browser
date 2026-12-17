# gui.battle_control.battle_session runtime API

- Module: gui.battle_control.battle_session
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:56Z
- Symbols: 224
- Resources: 0

## Runtime symbols

### gui.battle_control.battle_session

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ArenaDataProvider", 
    "AvatarRequestsController", 
    "BattleClientCache", 
    "BattleContext", 
    "BattleExitResult", 
    "BattleReplay", 
    "BattleSessionProvider", 
    "BigWorld", 
    "Event", 
    "IBattleSessionProvider", 
    "LOG_DEBUG", 
    "ListenersCollection", 
    "SeasonType", 
    "VEHICLE_VIEW_STATE", 
    "VIEW_COMPONENT_RULE", 
    "absolute_import", 
    "adisp_async", 
    "arena_visitor", 
    "avatar_getter", 
    "controllers", 
    "createComponentsBridge", 
    "g_playerEvents", 
    "g_tankActiveCamouflage", 
    "invitations", 
    "namedtuple", 
    "weakref"
  ]
}

### gui.battle_control.battle_session.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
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

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS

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

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.battle_session.ArenaDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "_ArenaDataProvider__accountVIDs", 
    "_ArenaDataProvider__addVehicleInfoVO", 
    "_ArenaDataProvider__avatarsVIDs", 
    "_ArenaDataProvider__checkRequiredData", 
    "_ArenaDataProvider__description", 
    "_ArenaDataProvider__findSquads", 
    "_ArenaDataProvider__getStateFlag", 
    "_ArenaDataProvider__invitationStatuses", 
    "_ArenaDataProvider__playerTeam", 
    "_ArenaDataProvider__playerVehicleID", 
    "_ArenaDataProvider__setPersonalDataOnce", 
    "_ArenaDataProvider__squadFinder", 
    "_ArenaDataProvider__teamsOnArena", 
    "_ArenaDataProvider__tryToGetRequiredData", 
    "_ArenaDataProvider__vInfoVOs", 
    "_ArenaDataProvider__vStatsVOs", 
    "addVehicleInfo", 
    "buildStatsData", 
    "buildVehiclesData", 
    "clear", 
    "clearInfo", 
    "clearStats", 
    "defaultInfo", 
    "getActiveVehiclesGenerator", 
    "getAlliesVehiclesNumber", 
    "getAllyTeams", 
    "getAllyVehiclesInfoIterator", 
    "getAttachedVehicleID", 
    "getEnemiesVehiclesNumber", 
    "getEnemyTeams", 
    "getMultiTeamsIndexes", 
    "getMultiTeamsType", 
    "getNumberOfSquads", 
    "getNumberOfTeam", 
    "getPersonalDescription", 
    "getPlayerGuiProps", 
    "getPlayerVehicleID", 
    "getReservesModifier", 
    "getSessionIDByVehID", 
    "getSquadSizes", 
    "getTeamIDsIterator", 
    "getTeamsOnArena", 
    "getVehIDByAccDBID", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "getVehicleStats", 
    "getVehiclesCountInPrebattle", 
    "getVehiclesInfoIterator", 
    "getVehiclesItemsGenerator", 
    "getVehiclesStatsIterator", 
    "getWinStatus", 
    "isAlly", 
    "isAllyTeam", 
    "isEnemyTeam", 
    "isGeneral", 
    "isMultipleTeams", 
    "isObserver", 
    "isPlayerObserver", 
    "isRequiredDataExists", 
    "isSquadMan", 
    "isTeamKiller", 
    "isVehiclePresented", 
    "lobbyContext", 
    "switchCurrentTeam", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updateVehicleDogTag", 
    "updateVehicleInfo", 
    "updateVehicleInteractiveStats", 
    "updateVehicleSpottedStatus", 
    "updateVehicleStats", 
    "updateVehicleStatus"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IArenaDataProvider"
  ]
}

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO

- Kind: method
- Signature: (self, vID, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfoVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__checkRequiredData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__findSquads

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__getStateFlag

- Kind: method
- Signature: (self, vID, flagName, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "flagName"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.addVehicleInfo

- Kind: method
- Signature: (self, vehicleID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.buildStatsData

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.buildVehiclesData

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.clearInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.clearStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.defaultInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getActiveVehiclesGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getAlliesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getAllyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getAllyVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getAttachedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getEnemiesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getEnemyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getMultiTeamsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getMultiTeamsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getNumberOfTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getPersonalDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getPlayerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getTeamIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getTeamsOnArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getVehIDByAccDBID

- Kind: method
- Signature: (self, accDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getVehicleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getVehiclesCountInPrebattle

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getVehiclesItemsGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getVehiclesStatsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.getWinStatus

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isAlly

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isAllyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isEnemyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isGeneral

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isMultipleTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isRequiredDataExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isTeamKiller

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.isVehiclePresented

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.switchCurrentTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateChatCommandState

- Kind: method
- Signature: (self, vID, chatCommandState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "chatCommandState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateGameModeSpecificStats

- Kind: method
- Signature: (self, vehicleID, isStatic, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isStatic", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateInvitationStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "include", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updatePlayerStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleDogTag

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleInfo

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleInteractiveStats

- Kind: method
- Signature: (self, iStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleSpottedStatus

- Kind: method
- Signature: (self, vID, spottedStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "spottedStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleStats

- Kind: method
- Signature: (self, vID, vStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.AvatarRequestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "sendInvites"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

### gui.battle_control.battle_session.AvatarRequestsController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.AvatarRequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.AvatarRequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.AvatarRequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.AvatarRequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.AvatarRequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.AvatarRequestsController.sendInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.AvatarRequestsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/requests/controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleClientCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_packRecord", 
    "_unpackRecord", 
    "_unpackRecordHeader", 
    "clear", 
    "getRecord", 
    "load", 
    "save"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IBattleClientCache"
  ]
}

### gui.battle_control.battle_session.BattleClientCache._packRecord

- Kind: method
- Signature: (cls, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleClientCache._unpackRecord

- Kind: method
- Signature: (cls, record, chunk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "record", 
      "chunk"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleClientCache._unpackRecordHeader

- Kind: method
- Signature: (cls, offset, buf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "offset", 
      "buf"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleClientCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleClientCache.getRecord

- Kind: method
- Signature: (self, recordClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recordClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleClientCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleClientCache.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_isInTeams", 
    "areQuestsEnabledForArena", 
    "createPlayerFullNameFormatter", 
    "extractLastArenaWinStatus", 
    "getArenaDP", 
    "getArenaDescriptionString", 
    "getArenaFrameLabel", 
    "getArenaRespawnIcon", 
    "getArenaScreenIcon", 
    "getArenaSmallIcon", 
    "getArenaTypeName", 
    "getArenaWinString", 
    "getBattleTypeIconPathBig", 
    "getBattleTypeIconPathSmall", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getPlayerFullName", 
    "getPlayerFullNameParts", 
    "getPlayerGuiProps", 
    "getPlayerName", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSessionIDByVehID", 
    "getTeamName", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "hasSquadRestrictions", 
    "isAlly", 
    "isCurrentPlayer", 
    "isEnemy", 
    "isGeneral", 
    "isInTeam", 
    "isInvitationEnabled", 
    "isObserver", 
    "isPlayerObserver", 
    "isSquadMan", 
    "isTeamKiller", 
    "resetPlayerFullNameFormatter", 
    "setLastArenaWinStatus", 
    "setPlayerFullNameFormatter", 
    "start", 
    "stop"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IBattleContext"
  ]
}

### gui.battle_control.battle_session.BattleContext._isInTeams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teams", 
      "vID", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.areQuestsEnabledForArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.createPlayerFullNameFormatter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.extractLastArenaWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getArenaDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getArenaFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getArenaRespawnIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getArenaScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getArenaSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getArenaTypeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getArenaWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getBattleTypeIconPathBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getBattleTypeIconPathSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getGuiEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "pName", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getPlayerFullNameParts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "pName", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getPlayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getSelectedQuestIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getSelectedQuestInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getTeamName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.hasSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isAlly

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isCurrentPlayer

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isEnemy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isGeneral

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isInTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teamIdx", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.isTeamKiller

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.resetPlayerFullNameFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.setLastArenaWinStatus

- Kind: method
- Signature: (self, winStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "winStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.setPlayerFullNameFormatter

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.start

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleContext.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleExitResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleExitResult(isDeserter, playerInfo)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDeserter", 
    "playerInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.battle_session.BattleExitResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleExitResult", 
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

### gui.battle_control.battle_session.BattleExitResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleExitResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleExitResult", 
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

### gui.battle_control.battle_session.BattleExitResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleExitResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleExitResult", 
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

### gui.battle_control.battle_session.BattleExitResult.isDeserter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleExitResult"
}

### gui.battle_control.battle_session.BattleExitResult.playerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleExitResult"
}

### gui.battle_control.battle_session.BattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_BattleSessionProvider__arenaDP", 
    "_BattleSessionProvider__arenaListeners", 
    "_BattleSessionProvider__arenaVisitor", 
    "_BattleSessionProvider__battleCache", 
    "_BattleSessionProvider__ctx", 
    "_BattleSessionProvider__dynamicRepo", 
    "_BattleSessionProvider__invitations", 
    "_BattleSessionProvider__isReplayPlaying", 
    "_BattleSessionProvider__onMapsTrainingExit", 
    "_BattleSessionProvider__pe_onBattleResultsReceived", 
    "_BattleSessionProvider__requestsCtrl", 
    "_BattleSessionProvider__sharedRepo", 
    "_BattleSessionProvider__viewComponentsBridge", 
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
    "skeletons.gui.battle_session.IBattleSessionProvider"
  ]
}

### gui.battle_control.battle_session.BattleSessionProvider._BattleSessionProvider__onMapsTrainingExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider._BattleSessionProvider__pe_onBattleResultsReceived

- Kind: method
- Signature: (self, isActiveVehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isActiveVehicle", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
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
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.addViewComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentID", 
      "component", 
      "rule"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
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
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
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
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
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
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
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
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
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
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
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
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.BattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_session.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.IBattleSessionProvider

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

### gui.battle_control.battle_session.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider", 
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

### gui.battle_control.battle_session.LOG_DEBUG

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

### gui.battle_control.battle_session.ListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ListenersCollection__battleCtx", 
    "_ListenersCollection__contacts", 
    "_ListenersCollection__invitations", 
    "_ListenersCollection__loader", 
    "_ListenersCollection__period", 
    "_ListenersCollection__positions", 
    "_ListenersCollection__teamsBases", 
    "_ListenersCollection__vehicles", 
    "_ListenersCollection__viewPoints", 
    "addController", 
    "clear", 
    "removeController", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.battle_session.ListenersCollection.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/listeners.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/listeners.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ListenersCollection.removeController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/listeners.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ListenersCollection.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/listeners.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.ListenersCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/listeners.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_session.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_session.SeasonType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.VEHICLE_VIEW_STATE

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

### gui.battle_control.battle_session.VIEW_COMPONENT_RULE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NONE", 
    "PROXY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_session.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.createComponentsBridge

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
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_session.g_playerEvents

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

### gui.battle_control.battle_session.g_tankActiveCamouflage

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

### gui.battle_control.battle_session.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__checkRequiredData (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__findSquads (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__getStateFlag (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.buildStatsData (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.clear (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.clearInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.clearStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.defaultInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getAllyTeams (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getAttachedVehicleID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getReservesModifier (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getSquadSizes (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getVehicleStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.getWinStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isAlly (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isAllyTeam (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isGeneral (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isObserver (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isSquadMan (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isTeamKiller (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.isVehiclePresented (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.switchCurrentTeam (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateVehicleDogTag (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateVehicleSpottedStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.battle_session.ArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider — INHERITS → skeletons.gui.battle_session.IArenaDataProvider (Runtime class __bases__)
- gui.battle_control.battle_session.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.battle_session.AvatarRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.battle_control.battle_session.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.battle_session.AvatarRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.battle_control.battle_session.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.battle_session.AvatarRequestsController.fini (Runtime class dictionary)
- gui.battle_control.battle_session.AvatarRequestsController — DECLARES_METHOD → gui.battle_control.battle_session.AvatarRequestsController.sendInvites (Runtime class dictionary)
- gui.battle_control.battle_session.AvatarRequestsController — INHERITS → gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.battle_control.battle_session.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_session.BattleClientCache._packRecord (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_session.BattleClientCache._unpackRecord (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_session.BattleClientCache._unpackRecordHeader (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_session.BattleClientCache.clear (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_session.BattleClientCache.getRecord (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_session.BattleClientCache.load (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_session.BattleClientCache.save (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache — INHERITS → skeletons.gui.battle_session.IBattleClientCache (Runtime class __bases__)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext._isInTeams (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.areQuestsEnabledForArena (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.createPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.extractLastArenaWinStatus (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getArenaDescriptionString (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getArenaFrameLabel (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getArenaRespawnIcon (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getArenaScreenIcon (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getArenaSmallIcon (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getArenaTypeName (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getArenaWinString (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getBattleTypeIconPathBig (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getBattleTypeIconPathSmall (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getFrameLabel (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getGuiEventType (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getPlayerFullNameParts (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getPlayerName (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getTeamName (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.hasSquadRestrictions (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isAlly (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isCurrentPlayer (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isEnemy (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isGeneral (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isInTeam (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isObserver (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isSquadMan (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.isTeamKiller (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.resetPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.setLastArenaWinStatus (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.setPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.start (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — DECLARES_METHOD → gui.battle_control.battle_session.BattleContext.stop (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext — INHERITS → skeletons.gui.battle_session.IBattleContext (Runtime class __bases__)
- gui.battle_control.battle_session.BattleExitResult — DECLARES_METHOD → gui.battle_control.battle_session.BattleExitResult._asdict (Runtime class dictionary)
- gui.battle_control.battle_session.BattleExitResult — DECLARES_METHOD → gui.battle_control.battle_session.BattleExitResult._make (Runtime class dictionary)
- gui.battle_control.battle_session.BattleExitResult — DECLARES_METHOD → gui.battle_control.battle_session.BattleExitResult._replace (Runtime class dictionary)
- gui.battle_control.battle_session.BattleExitResult — DECLARES_PROPERTY → gui.battle_control.battle_session.BattleExitResult.isDeserter (Runtime property descriptor)
- gui.battle_control.battle_session.BattleExitResult — DECLARES_PROPERTY → gui.battle_control.battle_session.BattleExitResult.playerInfo (Runtime property descriptor)
- gui.battle_control.battle_session.BattleExitResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider._BattleSessionProvider__onMapsTrainingExit (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider._BattleSessionProvider__pe_onBattleResultsReceived (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.BattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.BattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.BattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.BattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.BattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.BattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.BattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider — INHERITS → skeletons.gui.battle_session.IBattleSessionProvider (Runtime class __bases__)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_session.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_session.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_session.ListenersCollection — DECLARES_METHOD → gui.battle_control.battle_session.ListenersCollection.addController (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection — DECLARES_METHOD → gui.battle_control.battle_session.ListenersCollection.clear (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection — DECLARES_METHOD → gui.battle_control.battle_session.ListenersCollection.removeController (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection — DECLARES_METHOD → gui.battle_control.battle_session.ListenersCollection.start (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection — DECLARES_METHOD → gui.battle_control.battle_session.ListenersCollection.stop (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.battle_session.SeasonType — DECLARES_METHOD → gui.battle_control.battle_session.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.battle_control.battle_session.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_session.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_session.VIEW_COMPONENT_RULE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_session — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.battle_session — EXPOSES_RUNTIME_INSTANCE → gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.battle_control.battle_session — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.battle_session — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.battle_session — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.battle_session — IMPORTS → gui.battle_control.arena_info.invitations (Runtime module namespace reference)
- gui.battle_control.battle_session — IMPORTS → gui.battle_control.arena_visitor (Runtime module namespace reference)
- gui.battle_control.battle_session — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.battle_session — IMPORTS → gui.battle_control.controllers (Runtime module namespace reference)
- gui.battle_control.battle_session — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:56Z | runtime_introspection | Read-only REPL inventory: 224 symbols and 225 relationships.
