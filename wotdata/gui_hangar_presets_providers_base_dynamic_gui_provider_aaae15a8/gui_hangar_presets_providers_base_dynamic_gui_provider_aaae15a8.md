# gui.hangar_presets.providers.base_dynamic_gui_provider runtime API

- Module: gui.hangar_presets.providers.base_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:45Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### gui.hangar_presets.providers.base_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BONUS_CAPS", 
    "BaseHangarDynamicGuiProvider", 
    "BattleModifiers", 
    "BattleParams", 
    "EmptyHangarDynamicGuiProvider", 
    "EmptyLobbyHeaderFooterHelper", 
    "EmptyPresetsGetter", 
    "EmptyVehiclePlaylistsGuiHelper", 
    "IHangarDynamicGuiProvider", 
    "IPresetsGetter", 
    "IS_DEVELOPMENT", 
    "getDevGlobalModifiers", 
    "typing"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.ARENA_BONUS_TYPE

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

### gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS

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

### gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS", 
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

### gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS", 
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

### gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS", 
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

### gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS", 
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

### gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS", 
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

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "createAllBonusTypes", 
    "getBonusCapsOverrides", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getBonusCapsOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.BattleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 110, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_DEFAULT_BATTLE_MODIFIERS", 
    "_DEFAULT_PRESETS_GETTER", 
    "createAllBonusTypes", 
    "createByPrbEntity", 
    "getBattleModifiers", 
    "getBonusCapsOverrides", 
    "getDefaultBattleModifiers", 
    "getDefaultBonusCapsOverrides", 
    "getDefaultLobbyHeaderHelper", 
    "getDefaultMissionsHelper", 
    "getDefaultPresetsGetter", 
    "getDefaultSuggestedBonusType", 
    "getDefaultVehicleAutoSearchHelper", 
    "getDefaultVehicleMenuHelper", 
    "getDefaultVehiclePlaylistsHelper", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getPresetsGetter", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.createByPrbEntity

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getBonusCapsOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultBattleModifiers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultBonusCapsOverrides

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultLobbyHeaderHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultMissionsHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultPresetsGetter

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultSuggestedBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultVehicleAutoSearchHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultVehicleMenuHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultVehiclePlaylistsHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getFightControlTooltipData", 
    "getFooterType", 
    "getHeaderType", 
    "getSquadControlTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad", 
      "isFightBtnDisabled", 
      "isNavigationEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DEFAULT_AMMO_INJECT_VIEW_ALIAS", 
    "_DEFAULT_AMMO_SETUP_VIEW_ALIAS", 
    "getAmmoInjectViewAlias", 
    "getAmmoSetupViewAlias", 
    "getCarouselSettings", 
    "getDefaultAmmoInjectViewAlias", 
    "getDefaultAmmoSetupViewAlias", 
    "getDefaultCarouselSettings", 
    "getDefaultHangarAlertBlock", 
    "getDefaultHangarControlsHelper", 
    "getDefaultHangarHeaderBlock", 
    "getDefaultHangarWidgetAlias", 
    "getDefaultPreset", 
    "getHangarAlertBlock", 
    "getHangarControlsHelper", 
    "getHangarHeaderBlock", 
    "getHangarWidgetAlias", 
    "getPreset"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getAmmoInjectViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getAmmoSetupViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getCarouselSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultAmmoInjectViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultAmmoSetupViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultCarouselSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultHangarAlertBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultHangarControlsHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultHangarHeaderBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultHangarWidgetAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultPreset

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getHangarAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getHangarControlsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getHangarHeaderBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getHangarWidgetAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyVehiclePlaylistsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyVehiclePlaylistsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicle_playlists_helper.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "createAllBonusTypes", 
    "createByPrbEntity", 
    "getBattleModifiers", 
    "getBonusCapsOverrides", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getPresetsGetter", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.createByPrbEntity

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getBonusCapsOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getAmmoInjectViewAlias", 
    "getAmmoSetupViewAlias", 
    "getCarouselSettings", 
    "getHangarAlertBlock", 
    "getHangarControlsHelper", 
    "getHangarHeaderBlock", 
    "getHangarWidgetAlias", 
    "getPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getAmmoInjectViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getAmmoSetupViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getCarouselSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getHangarAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getHangarControlsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getHangarHeaderBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getHangarWidgetAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.hangar_presets.providers.base_dynamic_gui_provider.getDevGlobalModifiers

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
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 537, 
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

- gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.check (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.checkAll (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.checkAny (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.get (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BONUS_CAPS.init (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers._initFromConfig (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers._initFromDescr (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.descr (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.domain (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.get (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.getConstantsModification (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.getVehicleModification (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.haveDomain (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.haveScope (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.id (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.retrieveDescr (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers.scope (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getDefaultVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper.getFightControlTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper.getFooterType (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper.getHeaderType (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper.getSquadControlTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyLobbyHeaderFooterHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getDefaultPreset (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter.getPreset (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyVehiclePlaylistsGuiHelper — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyVehiclePlaylistsGuiHelper — INHERITS → gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter.getPreset (Runtime class dictionary)
- gui.hangar_presets.providers.base_dynamic_gui_provider.IPresetsGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.providers.base_dynamic_gui_provider — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:45Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 101 relationships.
