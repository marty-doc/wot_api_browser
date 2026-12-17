# gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics runtime API

- Module: gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:48Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BONUS_CAPS", 
    "HangarGuiDynamicEconomics", 
    "IHangarGuiController", 
    "ILobbyContext", 
    "dependency", 
    "typing"
  ]
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ARENA_BONUS_TYPE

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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS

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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HangarGuiDynamicEconomics__checkBonusCaps", 
    "_HangarGuiDynamicEconomics__checkCrystalRewards", 
    "_HangarGuiDynamicEconomics__lobbyContext", 
    "checkBonusCaps", 
    "checkCrystalRewards", 
    "checkCurrentBonusCaps", 
    "checkCurrentCrystalRewards", 
    "fini"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiDynamicEconomics"
  ]
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkBonusCaps

- Kind: method
- Signature: (self, bonusType, bonusCaps, guiProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "bonusCaps", 
      "guiProvider"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkCrystalRewards

- Kind: method
- Signature: (self, bonusType, guiProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "guiProvider"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.checkBonusCaps

- Kind: method
- Signature: (self, bonusType, bonusCaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "bonusCaps"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.checkCrystalRewards

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.checkCurrentBonusCaps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusCaps", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.checkCurrentCrystalRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController"
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController"
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController"
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext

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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext"
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext"
}

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

### gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.check (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.checkAll (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.checkAny (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.get (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.BONUS_CAPS.init (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkBonusCaps (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.checkBonusCaps (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.checkCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.checkCurrentBonusCaps (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.checkCurrentCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics.fini (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.HangarGuiDynamicEconomics — INHERITS → skeletons.gui.game_control.IHangarGuiDynamicEconomics (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.clear (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.update (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.hangar_presets.sub_systems.hangar_gui_dynamic_economics — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:48Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.
