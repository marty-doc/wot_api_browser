# gui.battle_results.components.common runtime API

- Module: gui.battle_results.components.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:03Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### gui.battle_results.components.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "AllyTeamClanTitle", 
    "ArenaDateTimeItem", 
    "ArenaDurationItem", 
    "ArenaDurationVO", 
    "ArenaIconItem", 
    "ArenaNameItem", 
    "ArenaShortTimeVO", 
    "BasesCapturedVO", 
    "ClanInfoBlock", 
    "ClansInfoBlock", 
    "EligibleForCrystalRewards", 
    "EnemyTeamClanTitle", 
    "EpicBattleBattleFinishResultBlock", 
    "FINISH_REASON", 
    "FinishResultMeta", 
    "IBattleSessionProvider", 
    "ONE_MINUTE", 
    "ObjectivesDestroyedVO", 
    "ObjectivesReachedVO", 
    "PlayerKillingTimeVO", 
    "R", 
    "RegularArenaFullNameItem", 
    "RegularFinishResultBlock", 
    "ShowRateSatisfactionCmp", 
    "SortieTeamsUiVisibility", 
    "StrongholdBattleFinishResultBlock", 
    "TeamsUiVisibility", 
    "UI_VISIBILITY", 
    "WinStatus", 
    "_ARENA_FULL_NAME_FORMAT", 
    "_ARENA_TYPE_EXT_FORMAT", 
    "_ARENA_TYPE_FORMAT", 
    "_TEAM_RESULT", 
    "backport", 
    "base", 
    "dependency", 
    "getArenaNameStr", 
    "getRegularFinishResultResource", 
    "i18n", 
    "makeArenaFullName", 
    "makeEpicBattleFinishResultLabel", 
    "makeRegularFinishResultLabel", 
    "playerSatisfactionSchema", 
    "style", 
    "toUpper"
  ]
}

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS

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

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_results.components.common.ARENA_GUI_TYPE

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

### gui.battle_results.components.common.AllyTeamClanTitle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.AllyTeamClanTitle._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.AllyTeamClanTitle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ArenaDateTimeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.ArenaDateTimeItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ArenaDateTimeItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ArenaDurationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.ArenaDurationItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ArenaDurationItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ArenaDurationVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.common.ArenaDurationItem"
  ]
}

### gui.battle_results.components.common.ArenaDurationVO._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ArenaDurationVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ArenaIconItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.ArenaIconItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ArenaIconItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ArenaNameItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.ArenaNameItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ArenaNameItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ArenaShortTimeVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.ArenaShortTimeVO._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ArenaShortTimeVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.BasesCapturedVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.BasesCapturedVO._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.BasesCapturedVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ClanInfoBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clanAbbrev", 
    "clanDBID", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.common.ClanInfoBlock.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.ClanInfoBlock"
}

### gui.battle_results.components.common.ClanInfoBlock.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.ClanInfoBlock"
}

### gui.battle_results.components.common.ClanInfoBlock.setRecord

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ClanInfoBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ClansInfoBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "allies", 
    "enemies", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.common.ClansInfoBlock.allies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.ClansInfoBlock"
}

### gui.battle_results.components.common.ClansInfoBlock.enemies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.ClansInfoBlock"
}

### gui.battle_results.components.common.ClansInfoBlock.setRecord

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ClansInfoBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.EligibleForCrystalRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.EligibleForCrystalRewards._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.EligibleForCrystalRewards", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.EnemyTeamClanTitle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.EnemyTeamClanTitle._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.EnemyTeamClanTitle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "finishReasonClarificationLabel", 
    "finishReasonLabel", 
    "fullResultLabel", 
    "sessionProvider", 
    "setRecord", 
    "shortResultLabel"
  ], 
  "bases": [
    "gui.battle_results.components.common.RegularFinishResultBlock"
  ]
}

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.finishReasonClarificationLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.finishReasonLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.fullResultLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.shortResultLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

### gui.battle_results.components.common.FINISH_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AFK", 
    "ALLY_KILLED", 
    "BASE", 
    "DAMAGE_DEALT", 
    "DESTROYED_OBJECTS", 
    "DRAW_RESOLVED_REASONS", 
    "EXTERMINATION", 
    "FAILURE", 
    "FIRST_KILL", 
    "OBJECTIVES_COMPLETED", 
    "OWN_VEHICLE_DESTROYED", 
    "RIGGED_BATTLE", 
    "SURVIVORS_LEFT", 
    "TECHNICAL", 
    "TIMEOUT", 
    "UNKNOWN", 
    "WIN_POINTS", 
    "WIN_POINTS_CAP"
  ], 
  "bases": []
}

### gui.battle_results.components.common.FinishResultMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.base.DictMeta"
  ]
}

### gui.battle_results.components.common.IBattleSessionProvider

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

### gui.battle_results.components.common.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider", 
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

### gui.battle_results.components.common.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.components.common.ObjectivesDestroyedVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.ObjectivesDestroyedVO._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ObjectivesDestroyedVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.ObjectivesReachedVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.ObjectivesReachedVO._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ObjectivesReachedVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.PlayerKillingTimeVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.PlayerKillingTimeVO._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.PlayerKillingTimeVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.RegularArenaFullNameItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.RegularArenaFullNameItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.RegularArenaFullNameItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.RegularFinishResultBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "finishReasonClarificationLabel", 
    "finishReasonLabel", 
    "fullResultLabel", 
    "setRecord", 
    "shortResultLabel"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.common.RegularFinishResultBlock.finishReasonClarificationLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

### gui.battle_results.components.common.RegularFinishResultBlock.finishReasonLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

### gui.battle_results.components.common.RegularFinishResultBlock.fullResultLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

### gui.battle_results.components.common.RegularFinishResultBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.RegularFinishResultBlock.shortResultLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

### gui.battle_results.components.common.ShowRateSatisfactionCmp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.ShowRateSatisfactionCmp._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.ShowRateSatisfactionCmp", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.SortieTeamsUiVisibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.common.TeamsUiVisibility"
  ]
}

### gui.battle_results.components.common.SortieTeamsUiVisibility._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.SortieTeamsUiVisibility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "finishReasonClarificationLabel", 
    "finishReasonLabel", 
    "fullResultLabel", 
    "sessionProvider", 
    "setRecord", 
    "shortResultLabel"
  ], 
  "bases": [
    "gui.battle_results.components.common.RegularFinishResultBlock"
  ]
}

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.finishReasonClarificationLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.finishReasonLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.fullResultLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.shortResultLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

### gui.battle_results.components.common.TeamsUiVisibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.common.TeamsUiVisibility._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.TeamsUiVisibility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.UI_VISIBILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SHOW_RESOURCES", 
    "SHOW_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.common.WinStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.common.WinStatus.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.WinStatus.fromWinnerTeam

- Kind: method
- Signature: (cls, winnerTeam, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.WinStatus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "winnerTeam", 
      "isAlly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.WinStatus.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.WinStatus.isDraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.WinStatus.isLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.WinStatus.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.WinStatus.isWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.common.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common._ARENA_FULL_NAME_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.common._ARENA_TYPE_EXT_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.common._ARENA_TYPE_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.common._TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.common.getArenaNameStr

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.getRegularFinishResultResource

- Kind: function
- Signature: (finishReason, teamResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "finishReason", 
      "teamResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.makeArenaFullName

- Kind: function
- Signature: (arenaTypeName, i18nKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaTypeName", 
      "i18nKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.makeEpicBattleFinishResultLabel

- Kind: function
- Signature: (finishReason, teamResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "finishReason", 
      "teamResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.makeRegularFinishResultLabel

- Kind: function
- Signature: (finishReason, teamResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "finishReason", 
      "teamResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.common.toUpper

- Kind: function
- Signature: (string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "string"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 342, 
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

- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_results.components.common.AllyTeamClanTitle — DECLARES_METHOD → gui.battle_results.components.common.AllyTeamClanTitle._convert (Runtime class dictionary)
- gui.battle_results.components.common.AllyTeamClanTitle — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaDateTimeItem — DECLARES_METHOD → gui.battle_results.components.common.ArenaDateTimeItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaDateTimeItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaDurationItem — DECLARES_METHOD → gui.battle_results.components.common.ArenaDurationItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaDurationItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaDurationVO — DECLARES_METHOD → gui.battle_results.components.common.ArenaDurationVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaDurationVO — INHERITS → gui.battle_results.components.common.ArenaDurationItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaIconItem — DECLARES_METHOD → gui.battle_results.components.common.ArenaIconItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaIconItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaNameItem — DECLARES_METHOD → gui.battle_results.components.common.ArenaNameItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaNameItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaShortTimeVO — DECLARES_METHOD → gui.battle_results.components.common.ArenaShortTimeVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaShortTimeVO — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.BasesCapturedVO — DECLARES_METHOD → gui.battle_results.components.common.BasesCapturedVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.BasesCapturedVO — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ClanInfoBlock — DECLARES_METHOD → gui.battle_results.components.common.ClanInfoBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.ClanInfoBlock — DECLARES_PROPERTY → gui.battle_results.components.common.ClanInfoBlock.clanAbbrev (Runtime property descriptor)
- gui.battle_results.components.common.ClanInfoBlock — DECLARES_PROPERTY → gui.battle_results.components.common.ClanInfoBlock.clanDBID (Runtime property descriptor)
- gui.battle_results.components.common.ClanInfoBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.common.ClansInfoBlock — DECLARES_METHOD → gui.battle_results.components.common.ClansInfoBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.ClansInfoBlock — DECLARES_PROPERTY → gui.battle_results.components.common.ClansInfoBlock.allies (Runtime property descriptor)
- gui.battle_results.components.common.ClansInfoBlock — DECLARES_PROPERTY → gui.battle_results.components.common.ClansInfoBlock.enemies (Runtime property descriptor)
- gui.battle_results.components.common.ClansInfoBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.common.EligibleForCrystalRewards — DECLARES_METHOD → gui.battle_results.components.common.EligibleForCrystalRewards._convert (Runtime class dictionary)
- gui.battle_results.components.common.EligibleForCrystalRewards — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.EnemyTeamClanTitle — DECLARES_METHOD → gui.battle_results.components.common.EnemyTeamClanTitle._convert (Runtime class dictionary)
- gui.battle_results.components.common.EnemyTeamClanTitle — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock — DECLARES_METHOD → gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.finishReasonClarificationLabel (Runtime property descriptor)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.finishReasonLabel (Runtime property descriptor)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.fullResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.shortResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock — INHERITS → gui.battle_results.components.common.RegularFinishResultBlock (Runtime class __bases__)
- gui.battle_results.components.common.FinishResultMeta — INHERITS → gui.battle_results.components.base.DictMeta (Runtime class __bases__)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_results.components.common.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.components.common.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.components.common.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.components.common.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.components.common.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.components.common.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_results.components.common.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.common.ObjectivesDestroyedVO — DECLARES_METHOD → gui.battle_results.components.common.ObjectivesDestroyedVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ObjectivesDestroyedVO — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ObjectivesReachedVO — DECLARES_METHOD → gui.battle_results.components.common.ObjectivesReachedVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ObjectivesReachedVO — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.PlayerKillingTimeVO — DECLARES_METHOD → gui.battle_results.components.common.PlayerKillingTimeVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.PlayerKillingTimeVO — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.RegularArenaFullNameItem — DECLARES_METHOD → gui.battle_results.components.common.RegularArenaFullNameItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.RegularArenaFullNameItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.RegularFinishResultBlock — DECLARES_METHOD → gui.battle_results.components.common.RegularFinishResultBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.RegularFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.RegularFinishResultBlock.finishReasonClarificationLabel (Runtime property descriptor)
- gui.battle_results.components.common.RegularFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.RegularFinishResultBlock.finishReasonLabel (Runtime property descriptor)
- gui.battle_results.components.common.RegularFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.RegularFinishResultBlock.fullResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.RegularFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.RegularFinishResultBlock.shortResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.RegularFinishResultBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.common.ShowRateSatisfactionCmp — DECLARES_METHOD → gui.battle_results.components.common.ShowRateSatisfactionCmp._convert (Runtime class dictionary)
- gui.battle_results.components.common.ShowRateSatisfactionCmp — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.SortieTeamsUiVisibility — DECLARES_METHOD → gui.battle_results.components.common.SortieTeamsUiVisibility._convert (Runtime class dictionary)
- gui.battle_results.components.common.SortieTeamsUiVisibility — INHERITS → gui.battle_results.components.common.TeamsUiVisibility (Runtime class __bases__)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock — DECLARES_METHOD → gui.battle_results.components.common.StrongholdBattleFinishResultBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.StrongholdBattleFinishResultBlock.finishReasonClarificationLabel (Runtime property descriptor)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.StrongholdBattleFinishResultBlock.finishReasonLabel (Runtime property descriptor)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.StrongholdBattleFinishResultBlock.fullResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock — DECLARES_PROPERTY → gui.battle_results.components.common.StrongholdBattleFinishResultBlock.shortResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock — INHERITS → gui.battle_results.components.common.RegularFinishResultBlock (Runtime class __bases__)
- gui.battle_results.components.common.TeamsUiVisibility — DECLARES_METHOD → gui.battle_results.components.common.TeamsUiVisibility._convert (Runtime class dictionary)
- gui.battle_results.components.common.TeamsUiVisibility — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.UI_VISIBILITY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.common.WinStatus — DECLARES_METHOD → gui.battle_results.components.common.WinStatus.empty (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus — DECLARES_METHOD → gui.battle_results.components.common.WinStatus.fromWinnerTeam (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus — DECLARES_METHOD → gui.battle_results.components.common.WinStatus.getStatus (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus — DECLARES_METHOD → gui.battle_results.components.common.WinStatus.isDraw (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus — DECLARES_METHOD → gui.battle_results.components.common.WinStatus.isLose (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus — DECLARES_METHOD → gui.battle_results.components.common.WinStatus.isValid (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus — DECLARES_METHOD → gui.battle_results.components.common.WinStatus.isWin (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.common._TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.common — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.common — IMPORTS → gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.components.common — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.common — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:03Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 117 relationships.
