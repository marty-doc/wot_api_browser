# arena_component_system.assembler_helper runtime API

- Module: arena_component_system.assembler_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:23Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### arena_component_system.assembler_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_CAP_COMPONENTS", 
    "AirdropsComponent", 
    "BattleRoyaleComponent", 
    "BerserkerEffectComponent", 
    "COMPONENT_ASSEMBLER", 
    "DestructibleEntitiesComponent", 
    "EpicBattleComponentAssembler", 
    "EpicRandomBattleComponentAssembler", 
    "ProtectionZoneComponent", 
    "SectorBaseArenaComponent", 
    "SectorsArenaComponent", 
    "StepRepairPointComponent", 
    "absolute_import"
  ]
}

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE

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

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS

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

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS", 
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

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS", 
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

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS", 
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

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS", 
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

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS", 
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

### arena_component_system.assembler_helper.AirdropsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "battleground.airdrops.Airdrops"
  ]
}

### arena_component_system.assembler_helper.BattleRoyaleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyaleComponent__battleRoyaleController", 
    "_BattleRoyaleComponent__sessionProvider", 
    "dailyBonusFactor", 
    "defeatedTeams", 
    "place", 
    "setBattleRoyalePlace", 
    "setDefeatedTeams"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.assembler_helper.BattleRoyaleComponent.dailyBonusFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent"
}

### arena_component_system.assembler_helper.BattleRoyaleComponent.defeatedTeams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent"
}

### arena_component_system.assembler_helper.BattleRoyaleComponent.place

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent"
}

### arena_component_system.assembler_helper.BattleRoyaleComponent.setBattleRoyalePlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/battle_royale_component.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BattleRoyaleComponent.setDefeatedTeams

- Kind: method
- Signature: (self, defeatedTeams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defeatedTeams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/battle_royale_component.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BerserkerEffectComponent__APPEARANCE_COMPONENT_NAME", 
    "_BerserkerEffectComponent__addEffect", 
    "_BerserkerEffectComponent__destroyEffect", 
    "_BerserkerEffectComponent__dynObjectsCache", 
    "_BerserkerEffectComponent__getLoaders", 
    "_BerserkerEffectComponent__onEffectLoaded", 
    "_BerserkerEffectComponent__onEquipmentComponentUpdated", 
    "_BerserkerEffectComponent__onVehicleUpgradeFinished", 
    "_BerserkerEffectComponent__onVehicleUpgradeStarted", 
    "_BerserkerEffectComponent__sessionProvider", 
    "_initialize", 
    "deactivate"
  ], 
  "bases": [
    "battleground.components.AvatarRelatedComponent"
  ]
}

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__addEffect

- Kind: method
- Signature: (self, vehicleId, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "endTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__destroyEffect

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__getLoaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onEffectLoaded

- Kind: method
- Signature: (self, effObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onEquipmentComponentUpdated

- Kind: method
- Signature: (self, _, vehicleID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "vehicleID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeFinished

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeStarted

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.BerserkerEffectComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addDestructibleEntity", 
    "destroy", 
    "destructibleEntities", 
    "getDestroyedEntityIds", 
    "getDestructibleEntity", 
    "getDestructibleEntityAndDestructibleIDByEntityID", 
    "getNearestDestructibleEntityID", 
    "getNumDestroyedEntities", 
    "getNumDestructibleEntities", 
    "getTotalRemainingHealthPercentage", 
    "removeDestructibleEntity", 
    "updateDestructibleEntityActiveState", 
    "updateDestructibleEntityDestructionState", 
    "updateDestructibleEntityFeedback", 
    "updateDestructibleEntityHealth"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.addDestructibleEntity

- Kind: method
- Signature: (self, destEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.destructibleEntities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestroyedEntityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestructibleEntity

- Kind: method
- Signature: (self, destId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestructibleEntityAndDestructibleIDByEntityID

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNearestDestructibleEntityID

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNumDestroyedEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNumDestructibleEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getTotalRemainingHealthPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.removeDestructibleEntity

- Kind: method
- Signature: (self, destEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityActiveState

- Kind: method
- Signature: (self, destEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityDestructionState

- Kind: method
- Signature: (self, destEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityFeedback

- Kind: method
- Signature: (self, destEntity, eventID, gunInstallationIndex, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "destEntity", 
      "eventID", 
      "gunInstallationIndex", 
      "damage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityHealth

- Kind: method
- Signature: (self, destEntity, newHealth, attackerID, attackReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "destEntity", 
      "newHealth", 
      "attackerID", 
      "attackReason", 
      "hitFlags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.EpicBattleComponentAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
  ]
}

### arena_component_system.assembler_helper.EpicBattleComponentAssembler.assembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.EpicBattleComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_battle_component_assembler.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.EpicBattleComponentAssembler.disassembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.EpicBattleComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_battle_component_assembler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
  ]
}

### arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler.assembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_random_battle_component_assembler.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler.disassembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_random_battle_component_assembler.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.ProtectionZoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addProtectionZone", 
    "getOwningTeamForZone", 
    "getProtectionZoneById", 
    "isPlayerInProtectedZone", 
    "isProtectionZoneActive", 
    "playerInProtectedZone", 
    "protectionZones", 
    "removeProtectionZone", 
    "setProtectionZoneActive"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.addProtectionZone

- Kind: method
- Signature: (self, protZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "protZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.getOwningTeamForZone

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.getProtectionZoneById

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.isPlayerInProtectedZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.isProtectionZoneActive

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.playerInProtectedZone

- Kind: method
- Signature: (self, zoneID, hasPlayerEntered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneID", 
      "hasPlayerEntered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.protectionZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.removeProtectionZone

- Kind: method
- Signature: (self, protZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "protZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.ProtectionZoneComponent.setProtectionZoneActive

- Kind: method
- Signature: (self, zoneID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneID", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState", 
    "addSectorBase", 
    "destroy", 
    "getBaseBySectorId", 
    "getCapturedBaseIDs", 
    "getCapturedSectorBaseIdsByLane", 
    "getDistanceToSectorBase", 
    "getNonCapturedSectorBaseIdsByLane", 
    "getNumCapturedBasesByLane", 
    "getNumNonCapturedActiveBasesByLane", 
    "getNumNonCapturedBasesByLane", 
    "getSectorBaseById", 
    "getSectorBasePlayerAction", 
    "getSectorForSectorBase", 
    "removeSectorBase", 
    "sectorBaseActiveStateChanged", 
    "sectorBaseCaptured", 
    "sectorBasePlayerAction", 
    "sectorBasePointsUpdated", 
    "sectorBases", 
    "stepSectorBasePlayerAction"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent._SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState

- Kind: method
- Signature: (self, lane, isCaptured)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lane", 
      "isCaptured"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.addSectorBase

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getBaseBySectorId

- Kind: method
- Signature: (self, sectorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getCapturedBaseIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getCapturedSectorBaseIdsByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lane"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getDistanceToSectorBase

- Kind: method
- Signature: (self, sectorBaseId, playerPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectorBaseId", 
      "playerPosition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getNonCapturedSectorBaseIdsByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lane"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumCapturedBasesByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lane"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumNonCapturedActiveBasesByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lane"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumNonCapturedBasesByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lane"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorBaseById

- Kind: method
- Signature: (self, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "baseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorBasePlayerAction

- Kind: method
- Signature: (self, sectorBaseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBaseId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorForSectorBase

- Kind: method
- Signature: (self, sectorBaseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBaseId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.removeSectorBase

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBaseActiveStateChanged

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBaseCaptured

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBasePlayerAction

- Kind: method
- Signature: (self, sectorBaseId, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sectorBaseId", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBasePointsUpdated

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sector_base_arena_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

### arena_component_system.assembler_helper.SectorBaseArenaComponent.stepSectorBasePlayerAction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

### arena_component_system.assembler_helper.SectorsArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SectorsArenaComponent__activateWaypointsForPlayer", 
    "addSector", 
    "currentPlayerSectorId", 
    "destroy", 
    "getActiveWaypointSectorGroupForPlayer", 
    "getActiveWaypointSectorGroupForPlayerGroup", 
    "getAllSectorsForPlayerGroup", 
    "getClosestWayPointForSectorAndTeam", 
    "getNeighbouringSectorIdsByOwnSectorId", 
    "getSectorById", 
    "getSectorGroupById", 
    "getWayPointBorderMarkerRepetitionRules", 
    "playerGroups", 
    "playerSectorGroupChanged", 
    "removeSector", 
    "sectorGroups", 
    "sectors", 
    "setWayPointBorderMarkerRepetitionRules", 
    "updateSector", 
    "updateSectorTransitionTime"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.assembler_helper.SectorsArenaComponent._SectorsArenaComponent__activateWaypointsForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.addSector

- Kind: method
- Signature: (self, sector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.currentPlayerSectorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

### arena_component_system.assembler_helper.SectorsArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayerGroup

- Kind: method
- Signature: (self, playerGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerGroupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.getAllSectorsForPlayerGroup

- Kind: method
- Signature: (self, playerGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.getClosestWayPointForSectorAndTeam

- Kind: method
- Signature: (self, sectorID, arenaType, teamID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "sectorID", 
      "arenaType", 
      "teamID", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.getNeighbouringSectorIdsByOwnSectorId

- Kind: method
- Signature: (self, ownSectorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ownSectorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.getSectorById

- Kind: method
- Signature: (self, sectorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.getSectorGroupById

- Kind: method
- Signature: (self, sectorGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorGroupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.getWayPointBorderMarkerRepetitionRules

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.playerGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

### arena_component_system.assembler_helper.SectorsArenaComponent.playerSectorGroupChanged

- Kind: method
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed, physicalSector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "newSectorGroupID", 
      "isAllowed", 
      "oldSectorGroupID", 
      "wasAllowed", 
      "physicalSector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.removeSector

- Kind: method
- Signature: (self, sector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.sectorGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

### arena_component_system.assembler_helper.SectorsArenaComponent.sectors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

### arena_component_system.assembler_helper.SectorsArenaComponent.setWayPointBorderMarkerRepetitionRules

- Kind: method
- Signature: (self, teamID, rule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teamID", 
      "rule"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.updateSector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sector", 
      "oldState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.SectorsArenaComponent.updateSectorTransitionTime

- Kind: method
- Signature: (self, sector, oldTime, newTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sector", 
      "oldTime", 
      "newTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.StepRepairPointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addStepRepairPoint", 
    "destroy", 
    "getClosestRepairPoint", 
    "getRepairPointPlayerAction", 
    "removeStepRepairPoint", 
    "repairPointPlayerActions", 
    "stepRepairPointActiveStateChanged", 
    "stepRepairPointPlayerAction", 
    "stepRepairPoints"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.assembler_helper.StepRepairPointComponent.addStepRepairPoint

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepRepairPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.StepRepairPointComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.StepRepairPointComponent.getClosestRepairPoint

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.StepRepairPointComponent.getRepairPointPlayerAction

- Kind: method
- Signature: (self, repairPointIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "repairPointIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.StepRepairPointComponent.removeStepRepairPoint

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepRepairPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.StepRepairPointComponent.repairPointPlayerActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

### arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPointActiveStateChanged

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepRepairPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPointPlayerAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime, pointsHealed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime", 
      "pointsHealed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- arena_component_system.assembler_helper.AirdropsComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.AirdropsComponent — INHERITS → battleground.airdrops.Airdrops (Runtime class __bases__)
- arena_component_system.assembler_helper.BattleRoyaleComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BattleRoyaleComponent.setBattleRoyalePlace (Runtime class dictionary)
- arena_component_system.assembler_helper.BattleRoyaleComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BattleRoyaleComponent.setDefeatedTeams (Runtime class dictionary)
- arena_component_system.assembler_helper.BattleRoyaleComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.BattleRoyaleComponent.dailyBonusFactor (Runtime property descriptor)
- arena_component_system.assembler_helper.BattleRoyaleComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.BattleRoyaleComponent.defeatedTeams (Runtime property descriptor)
- arena_component_system.assembler_helper.BattleRoyaleComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.BattleRoyaleComponent.place (Runtime property descriptor)
- arena_component_system.assembler_helper.BattleRoyaleComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__addEffect (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__destroyEffect (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__getLoaders (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onEffectLoaded (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onEquipmentComponentUpdated (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeFinished (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeStarted (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent._initialize (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — DECLARES_METHOD → arena_component_system.assembler_helper.BerserkerEffectComponent.deactivate (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent — INHERITS → battleground.components.AvatarRelatedComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.addDestructibleEntity (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.destroy (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestroyedEntityIds (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestructibleEntity (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestructibleEntityAndDestructibleIDByEntityID (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNearestDestructibleEntityID (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNumDestroyedEntities (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNumDestructibleEntities (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.getTotalRemainingHealthPercentage (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.removeDestructibleEntity (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityActiveState (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityDestructionState (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityFeedback (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityHealth (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.DestructibleEntitiesComponent.destructibleEntities (Runtime property descriptor)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.EpicBattleComponentAssembler — DECLARES_METHOD → arena_component_system.assembler_helper.EpicBattleComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.assembler_helper.EpicBattleComponentAssembler — DECLARES_METHOD → arena_component_system.assembler_helper.EpicBattleComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.assembler_helper.EpicBattleComponentAssembler — INHERITS → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler (Runtime class __bases__)
- arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler — DECLARES_METHOD → arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler — DECLARES_METHOD → arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler — INHERITS → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler (Runtime class __bases__)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.assembler_helper.ProtectionZoneComponent.addProtectionZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.assembler_helper.ProtectionZoneComponent.getOwningTeamForZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.assembler_helper.ProtectionZoneComponent.getProtectionZoneById (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.assembler_helper.ProtectionZoneComponent.isPlayerInProtectedZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.assembler_helper.ProtectionZoneComponent.isProtectionZoneActive (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.assembler_helper.ProtectionZoneComponent.playerInProtectedZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.assembler_helper.ProtectionZoneComponent.removeProtectionZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.assembler_helper.ProtectionZoneComponent.setProtectionZoneActive (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.ProtectionZoneComponent.protectionZones (Runtime property descriptor)
- arena_component_system.assembler_helper.ProtectionZoneComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent._SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.addSectorBase (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getBaseBySectorId (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getCapturedBaseIDs (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getCapturedSectorBaseIdsByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getDistanceToSectorBase (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getNonCapturedSectorBaseIdsByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumCapturedBasesByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumNonCapturedActiveBasesByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumNonCapturedBasesByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorBaseById (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorBasePlayerAction (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorForSectorBase (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.removeSectorBase (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBaseActiveStateChanged (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBaseCaptured (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBasePlayerAction (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBasePointsUpdated (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBases (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.SectorBaseArenaComponent.stepSectorBasePlayerAction (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorBaseArenaComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent._SectorsArenaComponent__activateWaypointsForPlayer (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.addSector (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayer (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayerGroup (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.getAllSectorsForPlayerGroup (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.getClosestWayPointForSectorAndTeam (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.getNeighbouringSectorIdsByOwnSectorId (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.getSectorById (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.getSectorGroupById (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.getWayPointBorderMarkerRepetitionRules (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.playerSectorGroupChanged (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.removeSector (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.setWayPointBorderMarkerRepetitionRules (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.updateSector (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.assembler_helper.SectorsArenaComponent.updateSectorTransitionTime (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.SectorsArenaComponent.currentPlayerSectorId (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.SectorsArenaComponent.playerGroups (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.SectorsArenaComponent.sectorGroups (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorsArenaComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.SectorsArenaComponent.sectors (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorsArenaComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.assembler_helper.StepRepairPointComponent.addStepRepairPoint (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.assembler_helper.StepRepairPointComponent.destroy (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.assembler_helper.StepRepairPointComponent.getClosestRepairPoint (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.assembler_helper.StepRepairPointComponent.getRepairPointPlayerAction (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.assembler_helper.StepRepairPointComponent.removeStepRepairPoint (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPointActiveStateChanged (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPointPlayerAction (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.StepRepairPointComponent.repairPointPlayerActions (Runtime property descriptor)
- arena_component_system.assembler_helper.StepRepairPointComponent — DECLARES_PROPERTY → arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPoints (Runtime property descriptor)
- arena_component_system.assembler_helper.StepRepairPointComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:23Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 108 relationships.
