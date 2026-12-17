# gui.app_loader.observers runtime API

- Module: gui.app_loader.observers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:41Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.app_loader.observers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCOUNT_KICK_REASONS", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "ARENA_PERIOD", 
    "AppLoaderObserver", 
    "BaseStateObserver", 
    "BattleLoadingObserver", 
    "BattlePageObserver", 
    "BattleReplay", 
    "BattleStateResetObserver", 
    "BigWorld", 
    "CreateLobbyObserver", 
    "DisconnectReason", 
    "GameplayStateID", 
    "GameplayStatesObserver", 
    "GuiGlobalSpaceID", 
    "IGameplayLogic", 
    "LobbyObserver", 
    "LoginObserver", 
    "NormalAppTracker", 
    "POP_UP_CRITERIA", 
    "PlayerEventID", 
    "PrebattleLoadingObserver", 
    "PredicativeSingleStateObserver", 
    "ReplayAppTracker", 
    "ReplayBattleLoadingObserver", 
    "ReplayBattlePageObserver", 
    "ReplayCreateBattleObserver", 
    "ReplayEnteringOnlineObserver", 
    "ReplayExitingOnlineObserver", 
    "ReplayFinishObserver", 
    "ReplayRewindObserver", 
    "ReplayVersionDiffersObserver", 
    "StateEvent", 
    "StateIdsObserver", 
    "StateObserversContainer", 
    "SwitchToBattleObserver", 
    "SwitchToLobbyObserver", 
    "WaitingObserver", 
    "WindowLayer", 
    "_BATTLE_OBSERVER_OVERRIDE_HANDLERS", 
    "dependency", 
    "extendBattleObserverList", 
    "makePredicatedObservers", 
    "partial", 
    "registerBattleObserverOverrideHandler", 
    "spaces", 
    "typing", 
    "weakref"
  ]
}

### gui.app_loader.observers.ACCOUNT_KICK_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "BAN", 
    "BAN_RANGE", 
    "CLIENT_INACTIVE", 
    "CURFEW_BAN", 
    "DEMO_ACCOUNT_BOOTCAMP_FAILURE", 
    "DOSSIERS_UNAVAILABLE", 
    "LOGIN_TO_OTHER_GAME", 
    "NO_CONNECTION", 
    "PRIVATE_CHANNEL_IS_DISABLED", 
    "PRIVATE_CHANNEL_NAME_PROTECTION", 
    "SERVER_SHUT_DOWN", 
    "SESSION_TRACKER_KICK", 
    "SPAM_PROTECTION_DOSSIER", 
    "SPAM_PROTECTION_PDATA", 
    "SPAM_PROTECTION_SHOP", 
    "STEAM_LOGIN_NOT_ALLOWED", 
    "SYSTEM_FAILURE", 
    "UNAVAILABLE_PERIPHERY", 
    "UNKNOWN", 
    "VERSION_MISMATCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS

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

### gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.app_loader.observers.ARENA_GUI_TYPE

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

### gui.app_loader.observers.ARENA_PERIOD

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

### gui.app_loader.observers.AppLoaderObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_proxy", 
    "clear"
  ], 
  "bases": [
    "gui.app_loader.observers.PredicativeSingleStateObserver"
  ]
}

### gui.app_loader.observers.AppLoaderObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.AppLoaderObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BattleLoadingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattleStateResetObserver"
  ]
}

### gui.app_loader.observers.BattleLoadingObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BattleLoadingObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BattlePageObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.BattlePageObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BattlePageObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BattlePageObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BattlePageObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BattleStateResetObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getStateIDs", 
    "onStateChanged", 
    "resetBattleState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.BattleStateResetObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BattleStateResetObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BattleStateResetObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BattleStateResetObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.BattleStateResetObserver.resetBattleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.BattleStateResetObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.CreateLobbyObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.CreateLobbyObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.CreateLobbyObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.DisconnectReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.GameplayStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.GameplayStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_GameplayStatesObserver__clearTracker", 
    "_GameplayStatesObserver__proxy", 
    "_GameplayStatesObserver__tracker", 
    "fini", 
    "gameplay", 
    "getStateIDs", 
    "init", 
    "isObservingState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.app_loader.observers.GameplayStatesObserver._GameplayStatesObserver__clearTracker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.GameplayStatesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.GameplayStatesObserver.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.GameplayStatesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.GameplayStatesObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.GameplayStatesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.GameplayStatesObserver.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.GameplayStatesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.GameplayStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.GameplayStatesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.GameplayStatesObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.GameplayStatesObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.GuiGlobalSpaceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.app_loader.observers.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.LobbyObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.LobbyObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.LobbyObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.LoginObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.LoginObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.LoginObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.NormalAppTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frameworks_common.state_machine.observers.StateObserversContainer"
  ]
}

### gui.app_loader.observers.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.PlayerEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.PrebattleLoadingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.PrebattleLoadingObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.PrebattleLoadingObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.PredicativeSingleStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_allPredicatesMatch", 
    "_predicates", 
    "addPredicate", 
    "onStateChanged", 
    "removePredicate"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

### gui.app_loader.observers.PredicativeSingleStateObserver._allPredicatesMatch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.PredicativeSingleStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.PredicativeSingleStateObserver.addPredicate

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.PredicativeSingleStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.PredicativeSingleStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.PredicativeSingleStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.PredicativeSingleStateObserver.removePredicate

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.PredicativeSingleStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayAppTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frameworks_common.state_machine.observers.StateObserversContainer"
  ]
}

### gui.app_loader.observers.ReplayBattleLoadingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReplayBattleLoadingObserver__isToggled", 
    "_ReplayBattleLoadingObserver__toggleID", 
    "getStateIDs", 
    "onEnterState", 
    "onStateChanged", 
    "resetBattleState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattleLoadingObserver"
  ]
}

### gui.app_loader.observers.ReplayBattleLoadingObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayBattleLoadingObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayBattleLoadingObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayBattleLoadingObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayBattleLoadingObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayBattleLoadingObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayBattleLoadingObserver.resetBattleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayBattleLoadingObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayBattlePageObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.ReplayBattlePageObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayBattlePageObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayCreateBattleObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ReplayCreateBattleObserver__isInvoked", 
    "onEnterState", 
    "resetBattleState"
  ], 
  "bases": [
    "gui.app_loader.observers.SwitchToBattleObserver"
  ]
}

### gui.app_loader.observers.ReplayCreateBattleObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayCreateBattleObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayCreateBattleObserver.resetBattleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayCreateBattleObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayEnteringOnlineObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.ReplayEnteringOnlineObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayEnteringOnlineObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayExitingOnlineObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.ReplayExitingOnlineObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayExitingOnlineObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayFinishObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.PredicativeSingleStateObserver"
  ]
}

### gui.app_loader.observers.ReplayFinishObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayFinishObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayRewindObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.ReplayRewindObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayRewindObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.ReplayVersionDiffersObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.ReplayVersionDiffersObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.ReplayVersionDiffersObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.StateEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.StateIdsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_stateIDs", 
    "getStateIDs", 
    "isObservingState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.app_loader.observers.StateIdsObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.StateIdsObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.StateIdsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.StateIdsObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.StateObserversContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_observers", 
    "addObserver", 
    "clear", 
    "isObservingState", 
    "onStateChanged", 
    "removeObserver"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.app_loader.observers.StateObserversContainer.addObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.StateObserversContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.StateObserversContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.StateObserversContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.StateObserversContainer.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.StateObserversContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.StateObserversContainer.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.StateObserversContainer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.StateObserversContainer.removeObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.StateObserversContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.SwitchToBattleObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createBattle", 
    "_destroyLobby", 
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattleStateResetObserver"
  ]
}

### gui.app_loader.observers.SwitchToBattleObserver._createBattle

- Kind: method
- Signature: (self, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.SwitchToBattleObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.SwitchToBattleObserver._destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.SwitchToBattleObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.SwitchToBattleObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.SwitchToBattleObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.SwitchToLobbyObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createLobby", 
    "_doCreate", 
    "_triggerID", 
    "getStateIDs", 
    "onStateChanged"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.SwitchToLobbyObserver._createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.SwitchToLobbyObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.SwitchToLobbyObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.SwitchToLobbyObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.SwitchToLobbyObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.SwitchToLobbyObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.WaitingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### gui.app_loader.observers.WaitingObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.observers.WaitingObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.WindowLayer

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

### gui.app_loader.observers.extendBattleObserverList

- Kind: function
- Signature: (battle, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "battle", 
      "proxy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.observers.makePredicatedObservers

- Kind: function
- Signature: (predicate, *observers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.app_loader.observers.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.observers.registerBattleObserverOverrideHandler

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/observers.py", 
    "first_line": 28, 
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

- gui.app_loader.observers.ACCOUNT_KICK_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.app_loader.observers.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.app_loader.observers.AppLoaderObserver — DECLARES_METHOD → gui.app_loader.observers.AppLoaderObserver.clear (Runtime class dictionary)
- gui.app_loader.observers.AppLoaderObserver — INHERITS → gui.app_loader.observers.PredicativeSingleStateObserver (Runtime class __bases__)
- gui.app_loader.observers.BaseStateObserver — DECLARES_METHOD → gui.app_loader.observers.BaseStateObserver.clear (Runtime class dictionary)
- gui.app_loader.observers.BaseStateObserver — DECLARES_METHOD → gui.app_loader.observers.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.app_loader.observers.BaseStateObserver — DECLARES_METHOD → gui.app_loader.observers.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.BaseStateObserver — DECLARES_METHOD → gui.app_loader.observers.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.app_loader.observers.BaseStateObserver — DECLARES_METHOD → gui.app_loader.observers.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.app_loader.observers.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.BattleLoadingObserver — DECLARES_METHOD → gui.app_loader.observers.BattleLoadingObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.BattleLoadingObserver — INHERITS → gui.app_loader.observers.BattleStateResetObserver (Runtime class __bases__)
- gui.app_loader.observers.BattlePageObserver — DECLARES_METHOD → gui.app_loader.observers.BattlePageObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.BattlePageObserver — DECLARES_METHOD → gui.app_loader.observers.BattlePageObserver.onExitState (Runtime class dictionary)
- gui.app_loader.observers.BattlePageObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.BattleStateResetObserver — DECLARES_METHOD → gui.app_loader.observers.BattleStateResetObserver.getStateIDs (Runtime class dictionary)
- gui.app_loader.observers.BattleStateResetObserver — DECLARES_METHOD → gui.app_loader.observers.BattleStateResetObserver.onStateChanged (Runtime class dictionary)
- gui.app_loader.observers.BattleStateResetObserver — DECLARES_METHOD → gui.app_loader.observers.BattleStateResetObserver.resetBattleState (Runtime class dictionary)
- gui.app_loader.observers.BattleStateResetObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.CreateLobbyObserver — DECLARES_METHOD → gui.app_loader.observers.CreateLobbyObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.CreateLobbyObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.DisconnectReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.GameplayStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.observers.GameplayStatesObserver._GameplayStatesObserver__clearTracker (Runtime class dictionary)
- gui.app_loader.observers.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.observers.GameplayStatesObserver.fini (Runtime class dictionary)
- gui.app_loader.observers.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.observers.GameplayStatesObserver.getStateIDs (Runtime class dictionary)
- gui.app_loader.observers.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.observers.GameplayStatesObserver.init (Runtime class dictionary)
- gui.app_loader.observers.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.observers.GameplayStatesObserver.isObservingState (Runtime class dictionary)
- gui.app_loader.observers.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.observers.GameplayStatesObserver.onStateChanged (Runtime class dictionary)
- gui.app_loader.observers.GameplayStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.app_loader.observers.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.start (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.stop (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — DECLARES_METHOD → gui.app_loader.observers.IGameplayLogic.tick (Runtime class dictionary)
- gui.app_loader.observers.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.LobbyObserver — DECLARES_METHOD → gui.app_loader.observers.LobbyObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.LobbyObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.LoginObserver — DECLARES_METHOD → gui.app_loader.observers.LoginObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.LoginObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.NormalAppTracker — INHERITS → frameworks_common.state_machine.observers.StateObserversContainer (Runtime class __bases__)
- gui.app_loader.observers.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.PlayerEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.PrebattleLoadingObserver — DECLARES_METHOD → gui.app_loader.observers.PrebattleLoadingObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.PrebattleLoadingObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.PredicativeSingleStateObserver — DECLARES_METHOD → gui.app_loader.observers.PredicativeSingleStateObserver._allPredicatesMatch (Runtime class dictionary)
- gui.app_loader.observers.PredicativeSingleStateObserver — DECLARES_METHOD → gui.app_loader.observers.PredicativeSingleStateObserver.addPredicate (Runtime class dictionary)
- gui.app_loader.observers.PredicativeSingleStateObserver — DECLARES_METHOD → gui.app_loader.observers.PredicativeSingleStateObserver.onStateChanged (Runtime class dictionary)
- gui.app_loader.observers.PredicativeSingleStateObserver — DECLARES_METHOD → gui.app_loader.observers.PredicativeSingleStateObserver.removePredicate (Runtime class dictionary)
- gui.app_loader.observers.PredicativeSingleStateObserver — INHERITS → frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.app_loader.observers.ReplayAppTracker — INHERITS → frameworks_common.state_machine.observers.StateObserversContainer (Runtime class __bases__)
- gui.app_loader.observers.ReplayBattleLoadingObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayBattleLoadingObserver.getStateIDs (Runtime class dictionary)
- gui.app_loader.observers.ReplayBattleLoadingObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayBattleLoadingObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.ReplayBattleLoadingObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayBattleLoadingObserver.onStateChanged (Runtime class dictionary)
- gui.app_loader.observers.ReplayBattleLoadingObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayBattleLoadingObserver.resetBattleState (Runtime class dictionary)
- gui.app_loader.observers.ReplayBattleLoadingObserver — INHERITS → gui.app_loader.observers.BattleLoadingObserver (Runtime class __bases__)
- gui.app_loader.observers.ReplayBattlePageObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayBattlePageObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.ReplayBattlePageObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.ReplayCreateBattleObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayCreateBattleObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.ReplayCreateBattleObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayCreateBattleObserver.resetBattleState (Runtime class dictionary)
- gui.app_loader.observers.ReplayCreateBattleObserver — INHERITS → gui.app_loader.observers.SwitchToBattleObserver (Runtime class __bases__)
- gui.app_loader.observers.ReplayEnteringOnlineObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayEnteringOnlineObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.ReplayEnteringOnlineObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.ReplayExitingOnlineObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayExitingOnlineObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.ReplayExitingOnlineObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.ReplayFinishObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayFinishObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.ReplayFinishObserver — INHERITS → gui.app_loader.observers.PredicativeSingleStateObserver (Runtime class __bases__)
- gui.app_loader.observers.ReplayRewindObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayRewindObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.ReplayRewindObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.ReplayVersionDiffersObserver — DECLARES_METHOD → gui.app_loader.observers.ReplayVersionDiffersObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.ReplayVersionDiffersObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.StateEvent — DECLARES_METHOD → gui.app_loader.observers.StateEvent.getArgument (Runtime class dictionary)
- gui.app_loader.observers.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers.StateIdsObserver — DECLARES_METHOD → gui.app_loader.observers.StateIdsObserver.getStateIDs (Runtime class dictionary)
- gui.app_loader.observers.StateIdsObserver — DECLARES_METHOD → gui.app_loader.observers.StateIdsObserver.isObservingState (Runtime class dictionary)
- gui.app_loader.observers.StateIdsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.app_loader.observers.StateObserversContainer — DECLARES_METHOD → gui.app_loader.observers.StateObserversContainer.addObserver (Runtime class dictionary)
- gui.app_loader.observers.StateObserversContainer — DECLARES_METHOD → gui.app_loader.observers.StateObserversContainer.clear (Runtime class dictionary)
- gui.app_loader.observers.StateObserversContainer — DECLARES_METHOD → gui.app_loader.observers.StateObserversContainer.isObservingState (Runtime class dictionary)
- gui.app_loader.observers.StateObserversContainer — DECLARES_METHOD → gui.app_loader.observers.StateObserversContainer.onStateChanged (Runtime class dictionary)
- gui.app_loader.observers.StateObserversContainer — DECLARES_METHOD → gui.app_loader.observers.StateObserversContainer.removeObserver (Runtime class dictionary)
- gui.app_loader.observers.StateObserversContainer — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.app_loader.observers.SwitchToBattleObserver — DECLARES_METHOD → gui.app_loader.observers.SwitchToBattleObserver._createBattle (Runtime class dictionary)
- gui.app_loader.observers.SwitchToBattleObserver — DECLARES_METHOD → gui.app_loader.observers.SwitchToBattleObserver._destroyLobby (Runtime class dictionary)
- gui.app_loader.observers.SwitchToBattleObserver — DECLARES_METHOD → gui.app_loader.observers.SwitchToBattleObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.SwitchToBattleObserver — INHERITS → gui.app_loader.observers.BattleStateResetObserver (Runtime class __bases__)
- gui.app_loader.observers.SwitchToLobbyObserver — DECLARES_METHOD → gui.app_loader.observers.SwitchToLobbyObserver._createLobby (Runtime class dictionary)
- gui.app_loader.observers.SwitchToLobbyObserver — DECLARES_METHOD → gui.app_loader.observers.SwitchToLobbyObserver.getStateIDs (Runtime class dictionary)
- gui.app_loader.observers.SwitchToLobbyObserver — DECLARES_METHOD → gui.app_loader.observers.SwitchToLobbyObserver.onStateChanged (Runtime class dictionary)
- gui.app_loader.observers.SwitchToLobbyObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.WaitingObserver — DECLARES_METHOD → gui.app_loader.observers.WaitingObserver.onEnterState (Runtime class dictionary)
- gui.app_loader.observers.WaitingObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- gui.app_loader.observers.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.app_loader.observers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.observers — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.app_loader.observers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.app_loader.observers — IMPORTS → gui.app_loader.spaces (Runtime module namespace reference)
- gui.app_loader.observers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.app_loader.observers — IMPORTS → typing (Runtime module namespace reference)
- gui.app_loader.observers — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:41Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 115 relationships.
