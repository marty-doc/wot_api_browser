# gui.battle_control.arena_info.arena_vos runtime API

- Module: gui.battle_control.arena_info.arena_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:49Z
- Symbols: 208
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.arena_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "BOT_DISPLAY_CLASS_NAMES", 
    "BOT_DISPLAY_STATUS", 
    "BattleRoyaleKeys", 
    "BotNamingType", 
    "ChatCommandVO", 
    "EPIC_BATTLE_KEYS", 
    "EPIC_RANDOM_KEYS", 
    "Enum", 
    "FLAG_ACTION", 
    "GameModeDataVO", 
    "IEventsCache", 
    "IGR_TYPE", 
    "LOG_ERROR", 
    "LocalizableBotName", 
    "PlayerInfoVO", 
    "PlayerRankedInfoVO", 
    "R", 
    "ROLE_TYPE", 
    "TEAM_PANEL_MODE", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_TAGS", 
    "Vehicle", 
    "VehicleActions", 
    "VehicleArenaInfoVO", 
    "VehicleArenaInteractiveStatsVO", 
    "VehicleArenaStatsDict", 
    "VehicleArenaStatsVO", 
    "VehicleMechanicKeys", 
    "VehicleSpottedStatus", 
    "VehicleTypeInfoVO", 
    "_BOT_CLASS_NAME_BY_STATUS", 
    "_BOT_NAME_PLACE_HOLDER", 
    "_BOT_SUFFIX_BY_STATUS", 
    "_DEFAULT_HAS_RESPAWNS", 
    "_DEFAULT_PHYSICAL_SECTOR", 
    "_DEFAULT_PLAYER_GROUP", 
    "_DEFAULT_PLAYER_RANK", 
    "_DELIVERY_STATUS", 
    "_INVALIDATE_OP", 
    "_PLAYER_STATUS", 
    "_VEHICLE_STATUS", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "cmp", 
    "collectDisplayedClassTagGetter", 
    "collectGameModeArenaInfoKeys", 
    "defaultdict", 
    "dependency", 
    "getSelectedByLayout", 
    "getVehicleDescrMechanicParams", 
    "getVehicleDescrMechanics", 
    "i18n", 
    "isBattleRoyaleTank", 
    "isObserver", 
    "isPremium", 
    "isPremiumIGR", 
    "layoutComposer", 
    "lmap", 
    "makeHtmlString", 
    "nations", 
    "operator", 
    "registerGameModeArenaInfoKeys", 
    "settings", 
    "total_ordering", 
    "typing", 
    "vehicle_getter", 
    "viewvalues"
  ]
}

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS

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

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS", 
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

### gui.battle_control.arena_info.arena_vos.ARENA_GUI_TYPE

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

### gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_CLASS_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AT_SPG_ELITE", 
    "BOSS", 
    "HEAVY_TANK_ELITE", 
    "LIGHT_TANK_ELITE", 
    "MEDIUM_TANK_ELITE", 
    "SPG_ELITE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOSS", 
    "ELITE", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.BotNamingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIG_TYPE", 
    "CREW_MEMBER", 
    "CUSTOM", 
    "DEFAULT", 
    "MASTER", 
    "VEHICLE_MODEL", 
    "_descriptions", 
    "_parseDict", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.BotNamingType.parse

- Kind: method
- Signature: (cls, typeString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.BotNamingType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeString"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.ChatCommandVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "activeChatCommand", 
    "chatCommandFlags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PLAYER_GROUP", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.battle_control.arena_info.arena_vos.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.FLAG_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CAPTURED", 
    "LOST", 
    "PICKED_UP_FROM_BASE", 
    "PICKED_UP_FROM_GROUND", 
    "RANGE"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.arena_vos.GameModeDataVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GameModeDataVO__internalData", 
    "_GameModeDataVO__sortingKeys", 
    "getValue", 
    "getValues", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.GameModeDataVO.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.GameModeDataVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.GameModeDataVO.getValues

- Kind: method
- Signature: (self, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.GameModeDataVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.GameModeDataVO.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.GameModeDataVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

### gui.battle_control.arena_info.arena_vos.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.arena_vos.LOG_ERROR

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

### gui.battle_control.arena_info.arena_vos.LocalizableBotName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONFIGS", 
    "create", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.LocalizableBotName.create

- Kind: method
- Signature: (namingType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.LocalizableBotName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "namingType"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4728, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.LocalizableBotName.parse

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.LocalizableBotName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PlayerInfoVO__compare", 
    "_PlayerInfoVO__getPersonaMissionIDs", 
    "accountDBID", 
    "avatarSessionID", 
    "clanAbbrev", 
    "eventsCache", 
    "fakeName", 
    "forbidInBattleInvitations", 
    "getPlayerFakeLabel", 
    "getPlayerLabel", 
    "getRandomPersonalMissions", 
    "igrType", 
    "isBot", 
    "isBotWithCustomName", 
    "isPrebattleCreator", 
    "isTeamKiller", 
    "name", 
    "personaMissionIDs", 
    "personalMissionInfo", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO._PlayerInfoVO__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO._PlayerInfoVO__getPersonaMissionIDs

- Kind: method
- Signature: (self, pQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getPlayerFakeLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getPlayerLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getRandomPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.isBot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.isBotWithCustomName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "invalidate", 
      "name", 
      "accountDBID", 
      "avatarSessionID", 
      "clanAbbrev", 
      "isPrebattleCreator", 
      "igrType", 
      "forbidInBattleInvitations", 
      "fakeName"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "", 
      "0", 
      "", 
      "", 
      "False", 
      "0", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.PlayerRankedInfoVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "rank", 
    "rankStep"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.ROLE_TYPE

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

### gui.battle_control.arena_info.arena_vos.TEAM_PANEL_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIDE", 
    "SHOW", 
    "SHOW_WITH_HP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_control.arena_info.arena_vos.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.arena_info.arena_vos.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.arena_info.arena_vos.VehicleActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_VehicleActions__ACTIONS", 
    "getBitMask", 
    "isHunting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.VehicleActions.getBitMask

- Kind: method
- Signature: (actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleActions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleActions.isHunting

- Kind: method
- Signature: (actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleActions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "_VehicleArenaInfoVO__compare", 
    "_VehicleArenaInfoVO__getInvitationStatus", 
    "_VehicleArenaInfoVO__getPlayerStatus", 
    "_VehicleArenaInfoVO__getVehicleStatus", 
    "_VehicleArenaInfoVO__prefixBadge", 
    "_VehicleArenaInfoVO__suffixBadge", 
    "_applyBotDisplayStatus", 
    "_applyBotName", 
    "badges", 
    "botDisplayStatus", 
    "classTagGetter", 
    "dogTag", 
    "dogTagModel", 
    "events", 
    "gameModeSpecific", 
    "getBadgeExtraInfo", 
    "getDisplayedClassTag", 
    "getDisplayedName", 
    "getIGRLabel", 
    "getImprovedRammingAnimationDamage", 
    "getPlayerStatusInTeam", 
    "getSquadID", 
    "getTypeInfo", 
    "hasDualAccuracy", 
    "invitationDeliveryStatus", 
    "isActionsDisabled", 
    "isAlive", 
    "isAutoShootGunVehicle", 
    "isChatCommandsDisabled", 
    "isDualGunVehicle", 
    "isEnemy", 
    "isObserver", 
    "isPlayer", 
    "isPlayerVehicle", 
    "isReady", 
    "isSPG", 
    "isSquadCreator", 
    "isSquadMan", 
    "isTeamKiller", 
    "isTwinGunVehicle", 
    "overriddenBadge", 
    "player", 
    "playerStatus", 
    "prebattleID", 
    "prestigeGradeMarkID", 
    "prestigeLevel", 
    "ranked", 
    "selectedBadge", 
    "selectedSuffixBadge", 
    "squadIndex", 
    "team", 
    "teamPanelMode", 
    "update", 
    "updateEvents", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updatePrestige", 
    "updateRanked", 
    "updateVehicleDogTag", 
    "updateVehicleStatus", 
    "vehicleID", 
    "vehicleStatus", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getInvitationStatus

- Kind: method
- Signature: (forbidInBattleInvitations=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "forbidInBattleInvitations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getPlayerStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTeamKiller"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getVehicleStatus

- Kind: method
- Signature: (isAlive=, isAvatarReady=, stopRespawn=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isAlive", 
      "isAvatarReady", 
      "stopRespawn"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._applyBotDisplayStatus

- Kind: method
- Signature: (self, classTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "classTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._applyBotName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getBadgeExtraInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getDisplayedClassTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getDisplayedName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getIGRLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getImprovedRammingAnimationDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getPlayerStatusInTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getSquadID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getTypeInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.hasDualAccuracy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isActionsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isAutoShootGunVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isChatCommandsDisabled

- Kind: method
- Signature: (self, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAlly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isDualGunVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isPlayerVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSPG

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSquadCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isTeamKiller

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isTwinGunVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.selectedBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.selectedSuffixBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invalidate", 
      "events"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateGameModeSpecificStats

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateInvitationStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "invalidate", 
      "include", 
      "exclude", 
      "forbidInBattleInvitations"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updatePlayerStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invalidate", 
      "isTeamKiller", 
      "isSquadMan"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updatePrestige

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invalidate", 
      "prestigeLevel", 
      "prestigeGradeMarkID"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateRanked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invalidate", 
      "ranked"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateVehicleDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invalidate", 
      "dogTag"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateVehicleStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "invalidate", 
      "isAlive", 
      "isAvatarReady", 
      "stopRespawn"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "capturePts", 
    "clear", 
    "damageDealt", 
    "deathCount", 
    "equipmentDamage", 
    "equipmentKills", 
    "flagActions", 
    "getCapturedFlags", 
    "getTotalDamage", 
    "resourceAbsorbed", 
    "stopRespawn", 
    "team", 
    "teamWinPoints", 
    "update", 
    "winPoints", 
    "xp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.getCapturedFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.getTotalDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO", 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "self", 
      "xp", 
      "damageDealt", 
      "capturePts", 
      "flagActions", 
      "winPoints", 
      "deathCount", 
      "resourceAbsorbed", 
      "stopRespawn", 
      "equipmentDamage", 
      "equipmentKills"
    ], 
    "code_flags": 16455, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "", 
      "0", 
      "0", 
      "0", 
      "False", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clearInteractiveStats"
  ], 
  "bases": [
    "collections.defaultdict"
  ]
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict.clearInteractiveStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_VehicleArenaStatsVO__chatCommand", 
    "_VehicleArenaStatsVO__frags", 
    "_VehicleArenaStatsVO__gameModeSpecific", 
    "_VehicleArenaStatsVO__interactive", 
    "_VehicleArenaStatsVO__spottedStatus", 
    "_VehicleArenaStatsVO__tkills", 
    "chatCommandState", 
    "clearGameModeSpecificStats", 
    "clearInteractiveStats", 
    "enemyKills", 
    "frags", 
    "gameModeSpecific", 
    "interactive", 
    "spottedStatus", 
    "stopRespawn", 
    "tkills", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInteractiveStats", 
    "updateSpottedStatus", 
    "updateVehicleStats", 
    "vehicleID", 
    "winPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.chatCommandState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.clearGameModeSpecificStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.clearInteractiveStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.enemyKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.frags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.gameModeSpecific

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.interactive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.spottedStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.stopRespawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateChatCommandState

- Kind: method
- Signature: (self, chatCommandState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatCommandState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateGameModeSpecificStats

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateInteractiveStats

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateSpottedStatus

- Kind: method
- Signature: (self, spottedStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spottedStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateVehicleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "frags", 
      "tkills"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.winPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

### gui.battle_control.arena_info.arena_vos.VehicleMechanicKeys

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

### gui.battle_control.arena_info.arena_vos.VehicleSpottedStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT", 
    "SPOTTED", 
    "UNSPOTTED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_VehicleTypeInfoVO__compare", 
    "_VehicleTypeInfoVO__setVehicleData", 
    "chassisType", 
    "classTag", 
    "compactDescr", 
    "getClassName", 
    "getOrderByClass", 
    "guiName", 
    "hasDualAccuracy", 
    "iconName", 
    "iconPath", 
    "improvedRammingAnimationDamage", 
    "isAutoShootGunVehicle", 
    "isDualGunVehicle", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isPremiumIGR", 
    "isTwinGunVehicle", 
    "level", 
    "maxHealth", 
    "name", 
    "nationID", 
    "role", 
    "shortName", 
    "shortNameWithPrefix", 
    "strCompactDescr", 
    "tags", 
    "turretYawLimits", 
    "update", 
    "vehicleMechanics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO._VehicleTypeInfoVO__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO._VehicleTypeInfoVO__setVehicleData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "maxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.getClassName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.getOrderByClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invalidate", 
      "vehicleType", 
      "maxHealth"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos._BOT_NAME_PLACE_HOLDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.arena_info.arena_vos._DEFAULT_HAS_RESPAWNS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.battle_control.arena_info.arena_vos._DEFAULT_PHYSICAL_SECTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.arena_info.arena_vos._DEFAULT_PLAYER_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.arena_info.arena_vos._DEFAULT_PLAYER_RANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.arena_info.arena_vos._DELIVERY_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.arena_vos._INVALIDATE_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.arena_vos._PLAYER_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IS_ACTION_DISABLED", 
    "IS_PLAYER_SELECTED", 
    "IS_SQUAD_MAN", 
    "IS_SQUAD_PERSONAL", 
    "IS_TEAM_KILLER", 
    "IS_VOIP_DISABLED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.arena_vos._VEHICLE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "IS_ALIVE", 
    "IS_READY", 
    "NOT_AVAILABLE", 
    "STOP_RESPAWN"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.arena_vos.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### gui.battle_control.arena_info.arena_vos.collectDisplayedClassTagGetter

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.collectGameModeArenaInfoKeys

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_control.arena_info.arena_vos.getSelectedByLayout

- Kind: function
- Signature: (badgesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "badgesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/badges_loader.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.getVehicleDescrMechanicParams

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
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.getVehicleDescrMechanics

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

### gui.battle_control.arena_info.arena_vos.isBattleRoyaleTank

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.isObserver

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.isPremium

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.isPremiumIGR

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.layoutComposer

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

### gui.battle_control.arena_info.arena_vos.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### gui.battle_control.arena_info.arena_vos.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_vos.registerGameModeArenaInfoKeys

- Kind: function
- Signature: (guiType, gameModeSpecificKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "gameModeSpecificKeys"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.total_ordering

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_vos.viewvalues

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
    "first_line": 296, 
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

- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_CLASS_NAMES — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_STATUS — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.BotNamingType — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.BotNamingType.parse (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BotNamingType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.ChatCommandVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.Enum — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.Enum._convert (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.GameModeDataVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.GameModeDataVO.getValue (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.GameModeDataVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.GameModeDataVO.getValues (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.GameModeDataVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.GameModeDataVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.GameModeDataVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.fini (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.init (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.start (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.stop (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.IEventsCache.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.LocalizableBotName — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.LocalizableBotName.create (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.LocalizableBotName — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.LocalizableBotName.parse (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.LocalizableBotName — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.PlayerInfoVO._PlayerInfoVO__compare (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.PlayerInfoVO._PlayerInfoVO__getPersonaMissionIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getPlayerFakeLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getPlayerLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getRandomPersonalMissions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.PlayerInfoVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.PlayerInfoVO.isBot (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.PlayerInfoVO.isBotWithCustomName (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.PlayerRankedInfoVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.TEAM_PANEL_MODE — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleActions — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleActions.getBitMask (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleActions — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleActions.isHunting (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleActions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__compare (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getPlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._applyBotDisplayStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._applyBotName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getBadgeExtraInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getDisplayedClassTag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getDisplayedName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getIGRLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getImprovedRammingAnimationDamage (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getPlayerStatusInTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getSquadID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getTypeInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.hasDualAccuracy (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isActionsDisabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isAlive (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isAutoShootGunVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isChatCommandsDisabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isDualGunVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isEnemy (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isPlayer (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isReady (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSPG (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSquadCreator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSquadMan (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isTwinGunVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updatePrestige (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateRanked (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateVehicleDogTag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.selectedBadge (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.selectedSuffixBadge (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.getCapturedFlags (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.getTotalDamage (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict.clearInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict — INHERITS → collections.defaultdict (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.clearGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.clearInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateSpottedStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.chatCommandState (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.enemyKills (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.frags (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.gameModeSpecific (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.interactive (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.spottedStatus (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.stopRespawn (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.tkills (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.winPoints (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleSpottedStatus — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO._VehicleTypeInfoVO__compare (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO._VehicleTypeInfoVO__setVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.getClassName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.getOrderByClass (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO — DECLARES_METHOD → gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos._DELIVERY_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos._INVALIDATE_OP — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos._PLAYER_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos._VEHICLE_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos — EXPOSES_RUNTIME_INSTANCE → gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF (Instance found in module global namespace)
- gui.battle_control.arena_info.arena_vos — IMPORTS → gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → gui.battle_control.vehicle_getter (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → nations (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → operator (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:49Z | runtime_introspection | Read-only REPL inventory: 208 symbols and 191 relationships.
