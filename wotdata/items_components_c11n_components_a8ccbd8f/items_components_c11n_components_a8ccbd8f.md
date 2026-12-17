# items.components.c11n_components runtime API

- Module: items.components.c11n_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:54Z
- Symbols: 179
- Resources: 0

## Runtime symbols

### items.components.c11n_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 105, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "ApplyArea", 
    "AttachmentItem", 
    "AttachmentSize", 
    "AttachmentTags", 
    "BaseCustomizationItem", 
    "C11N_PROGRESS_LEVEL_IDX", 
    "C11N_PROGRESS_PROGRESS_IDX", 
    "C11N_PROGRESS_VALUE_IDX", 
    "CUSTOMIZATION_SLOTS_VEHICLE_PARTS", 
    "CamouflageItem", 
    "CamouflageTilingType", 
    "CustomizationCache", 
    "CustomizationDisplayType", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DEFAULT_QUEST_START_TIME", 
    "DEFAULT_SCALE_FACTOR_ID", 
    "DecalItem", 
    "DecalType", 
    "DecalTypeNames", 
    "EDITING_STYLE_REASONS", 
    "EMPTY_ITEM_ID", 
    "EditingStyleReason", 
    "EmissionParams", 
    "Font", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "IS_EDITOR", 
    "InsigniaItem", 
    "ItemGroup", 
    "ItemTags", 
    "ItemsFilter", 
    "ItemsFilterNode", 
    "LOG_CURRENT_EXCEPTION", 
    "MAX_CAMOUFLAGE_PATTERN_SIZE", 
    "MAX_USERS_PROJECTION_DECALS", 
    "Math", 
    "ModificationItem", 
    "Options", 
    "PROJECTION_DECALS_SCALE_ID_VALUES", 
    "PaintItem", 
    "PersonalNumberItem", 
    "PriceGroup", 
    "ProgressForCustomization", 
    "ProjectionDecalFormTags", 
    "ProjectionDecalItem", 
    "QuestProgressForCustomization", 
    "ReflectionMetaclass", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SLOT_TYPE_NAMES", 
    "SeasonType", 
    "SequenceItem", 
    "SoftException", 
    "StatTrackerItem", 
    "StyleItem", 
    "TYPE_CHECKING", 
    "Union", 
    "VehicleFilter", 
    "VehicleFilterNode", 
    "_Filter", 
    "_adjustProgression", 
    "_adjustSerialNumber", 
    "_validateApplyTo", 
    "_validateAttachment", 
    "_validateCamouflage", 
    "_validateDependencies", 
    "_validateItem", 
    "_validatePersonalNumber", 
    "_validateProgression", 
    "_validateProjectionDecal", 
    "_validateSerialNumber", 
    "_validateStyle", 
    "_validateStyleProgression", 
    "absolute_import", 
    "adjustToAllowedStatTrackerNumber", 
    "bisect", 
    "constructProgression", 
    "deepcopy", 
    "getAvailableDecalRegions", 
    "getAvailablePaintRegions", 
    "getAvailableSlotsCount", 
    "getItemSlotType", 
    "getSlotType", 
    "getVehicleAttachmentSlotParams", 
    "getVehicleProjectionDecalSlotParams", 
    "getVehicleSlotParams", 
    "isPersonalNumberAllowed", 
    "isVehicleHasSlots", 
    "items", 
    "itertools", 
    "lmap", 
    "lru_cache", 
    "operator", 
    "partial", 
    "reduce", 
    "shared_components", 
    "splitIntDescr", 
    "validateCustomizationEnabled", 
    "validateCustomizationTypeEnabled", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "with_metaclass", 
    "xrange"
  ]
}

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS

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

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS", 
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

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS", 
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

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS", 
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

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS", 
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

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS", 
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

### items.components.c11n_components.ApplyArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ApplyArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appliedTo", 
      "appliedRange"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "65535"
    ], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.AttachmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "allSlots", 
    "applyType", 
    "attachmentLogic", 
    "crashModelName", 
    "hangarModelName", 
    "itemType", 
    "leftModelName", 
    "modelName", 
    "rightModelName", 
    "rotatable", 
    "scalable", 
    "scaleFactorId", 
    "sequenceId", 
    "size"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.AttachmentItem.rotatable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.AttachmentItem"
}

### items.components.c11n_components.AttachmentItem.scalable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.AttachmentItem"
}

### items.components.c11n_components.AttachmentItem.scaleFactorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.AttachmentItem"
}

### items.components.c11n_components.AttachmentSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.AttachmentTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "ROTATABLE", 
    "SCALABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.BaseCustomizationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_copy", 
    "allSlots", 
    "compactDescr", 
    "customizationDisplayType", 
    "description", 
    "filter", 
    "hasBattleEffect", 
    "i18n", 
    "id", 
    "isHiddenInUI", 
    "isProgressionRewindEnabled", 
    "isProgressive", 
    "isQuestsProgression", 
    "isRare", 
    "isStyleOnly", 
    "isUnique", 
    "isUnlocked", 
    "isVehicleBound", 
    "itemType", 
    "longDescriptionSpecial", 
    "makeIntDescr", 
    "matchVehicleType", 
    "maxNumber", 
    "name", 
    "parentGroup", 
    "priceGroup", 
    "priceGroupTags", 
    "progression", 
    "rarity", 
    "requiredToken", 
    "requiredTokenCount", 
    "season", 
    "shortDescriptionSpecial", 
    "tags", 
    "texture", 
    "userKey", 
    "userString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.BaseCustomizationItem._copy

- Kind: method
- Signature: (self, newItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.hasBattleEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.isHiddenInUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.isProgressionRewindEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.isProgressive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.isQuestsProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.isRare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.isStyleOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.isUnlocked

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.isVehicleBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.makeIntDescr

- Kind: method
- Signature: (cls, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.matchVehicleType

- Kind: method
- Signature: (self, vehTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.BaseCustomizationItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.userKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.BaseCustomizationItem.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

### items.components.c11n_components.C11N_PROGRESS_LEVEL_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.C11N_PROGRESS_PROGRESS_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.C11N_PROGRESS_VALUE_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.CamouflageItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "allSlots", 
    "compatibleParts", 
    "componentsCovering", 
    "emissionParams", 
    "glossMetallicSettings", 
    "invisibilityFactor", 
    "itemType", 
    "normalMapSettings", 
    "palettes", 
    "rotation", 
    "scales", 
    "styleId", 
    "tiling", 
    "tilingSettings"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.CamouflageTilingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ABSOLUTE", 
    "LEGACY", 
    "NONE", 
    "RANGE", 
    "RELATIVE", 
    "RELATIVEWITHFACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.CustomizationCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_CustomizationCache__questStyles", 
    "_CustomizationCache__victimStyles", 
    "adjustProgression", 
    "adjustSerialNumber", 
    "attachments", 
    "camouflages", 
    "customizationWithProgression", 
    "decals", 
    "defaultColors", 
    "defaultInsignias", 
    "defaultPlayerEmblems", 
    "fonts", 
    "getQuestProgressionStyles", 
    "getVictimStyles", 
    "insignias", 
    "isVehicleBound", 
    "itemGroupByProgressionBonusType", 
    "itemToPriceGroup", 
    "itemToQuestProgressionStyle", 
    "itemTypes", 
    "levels", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "projection_decals", 
    "sequences", 
    "splitByVehicleBound", 
    "stat_trackers", 
    "styles", 
    "topVehiclesByNation", 
    "validateOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.CustomizationCache.adjustProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.CustomizationCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "outfit", 
      "progressionStorage", 
      "itemForce"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.CustomizationCache.adjustSerialNumber

- Kind: method
- Signature: (self, outfit, serialNumberStorage, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.CustomizationCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "outfit", 
      "serialNumberStorage", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.CustomizationCache.getQuestProgressionStyles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.CustomizationCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.CustomizationCache.getVictimStyles

- Kind: method
- Signature: (self, hunting, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.CustomizationCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hunting", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.CustomizationCache.isVehicleBound

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.CustomizationCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.CustomizationCache.splitByVehicleBound

- Kind: method
- Signature: (self, itemsDict, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.CustomizationCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemsDict", 
      "vehType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.CustomizationCache.validateOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.CustomizationCache", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "outfit", 
      "progressionStorage", 
      "serialNumbersStorage", 
      "tokens", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "15"
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.CustomizationDisplayType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORICAL", 
    "NON_HISTORICAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.DEFAULT_QUEST_START_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.DEFAULT_SCALE_FACTOR_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.DecalItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "allSlots", 
    "canBeMirrored", 
    "emissionParams", 
    "itemType", 
    "type"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.DecalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.EDITING_STYLE_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "IS_EDITABLE", 
    "NOT_EDITABLE", 
    "NOT_HAVE_ANY_PROGRESSIVE_DECALS", 
    "NOT_REACHED_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.EditingStyleReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.EmissionParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### items.components.c11n_components.Font

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "alphabet", 
    "compactDescr", 
    "id", 
    "itemType", 
    "mask", 
    "texture"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.Font.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.Font"
}

### items.components.c11n_components.HIDDEN_CAMOUFLAGE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.c11n_components.InsigniaItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "allSlots", 
    "alphabet", 
    "atlas", 
    "canBeMirrored", 
    "itemType"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.ItemGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "compactDescr", 
    "id", 
    "itemPrototype", 
    "itemType", 
    "makeIntDescr", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.ItemGroup.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.ItemGroup"
}

### items.components.c11n_components.ItemGroup.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.ItemGroup"
}

### items.components.c11n_components.ItemGroup.makeIntDescr

- Kind: method
- Signature: (cls, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ItemGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.ItemTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.ItemsFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "match"
  ], 
  "bases": [
    "items.components.c11n_components._Filter"
  ]
}

### items.components.c11n_components.ItemsFilter.match

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ItemsFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.ItemsFilterNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "customizationDisplayType", 
    "ids", 
    "itemGroupNames", 
    "matchItem", 
    "tags", 
    "types"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.ItemsFilterNode.matchItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ItemsFilterNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.MAX_CAMOUFLAGE_PATTERN_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.MAX_USERS_PROJECTION_DECALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.c11n_components.ModificationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "allSlots", 
    "effects", 
    "getEffectValue", 
    "getToggleValue", 
    "itemType", 
    "useNewWear"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.ModificationItem.getEffectValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ModificationItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "type", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.ModificationItem.getToggleValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.ModificationItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.Options

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMBO_MIRRORED", 
    "MIRRORED_HORIZONTALLY", 
    "MIRRORED_VERTICALLY", 
    "NONE", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS_VALUE", 
    "RANGE"
  ], 
  "bases": []
}

### items.components.c11n_components.PaintItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "allSlots", 
    "color", 
    "getAmount", 
    "gloss", 
    "itemType", 
    "metallic", 
    "usageCosts"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.PaintItem.getAmount

- Kind: method
- Signature: (self, parts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.PaintItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.PersonalNumberItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PersonalNumberItem__prohibitedNumbers", 
    "allSlots", 
    "compatibleParts", 
    "digitsCount", 
    "fontInfo", 
    "getProhibitedNumbers", 
    "isMirrored", 
    "itemType", 
    "previewTexture", 
    "setProhibitedNumbers"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.PersonalNumberItem.getProhibitedNumbers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.PersonalNumberItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.PersonalNumberItem.setProhibitedNumbers

- Kind: method
- Signature: (cls, prohibitedNumbers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.PersonalNumberItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prohibitedNumbers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.PriceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "compactDescr", 
    "id", 
    "itemType", 
    "name", 
    "notInShop", 
    "price", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.PriceGroup.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.PriceGroup"
}

### items.components.c11n_components.ProgressForCustomization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "autoGrantCount", 
    "autobound", 
    "bonusTypes", 
    "defaultLvl", 
    "levels", 
    "priceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.ProjectionDecalFormTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.ProjectionDecalItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "allSlots", 
    "canBeMirroredHorizontally", 
    "canBeMirroredOnlyVertically", 
    "canBeMirroredVertically", 
    "emissionParams", 
    "glossTexture", 
    "itemType", 
    "scaleFactorId"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.ProjectionDecalItem.canBeMirroredOnlyVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.ProjectionDecalItem"
}

### items.components.c11n_components.ProjectionDecalItem.canBeMirroredVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.ProjectionDecalItem"
}

### items.components.c11n_components.QuestProgressForCustomization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_groupTokens", 
    "getFinishTimes", 
    "getGroupTokens", 
    "getItemsForGroup", 
    "getLevel", 
    "getTotalCount", 
    "getUnlockedCount", 
    "getUnlocks", 
    "isEverythingUnlocked", 
    "isGroupConcurrent", 
    "isGroupKnown", 
    "iterateItems", 
    "styleId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.QuestProgressForCustomization.getFinishTimes

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.getGroupTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.getItemsForGroup

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.getLevel

- Kind: method
- Signature: (self, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.getUnlockedCount

- Kind: method
- Signature: (self, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.getUnlocks

- Kind: method
- Signature: (self, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.isEverythingUnlocked

- Kind: method
- Signature: (self, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.isGroupConcurrent

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.isGroupKnown

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.QuestProgressForCustomization.iterateItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokens", 
      "itemsFunc"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.SLOT_DEFAULT_ALLOWED_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.c11n_components.SLOT_TYPE_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECALS", 
    "EDITABLE_STYLE_DELETABLE", 
    "EFFECT", 
    "EMBLEM", 
    "FIXED", 
    "FIXED_EMBLEM", 
    "FIXED_INSCRIPTION", 
    "FIXED_PROJECTION_DECAL", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "PAINT", 
    "PROJECTION_DECAL", 
    "STAT_TRACKER", 
    "STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.SeasonType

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

### items.components.c11n_components.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.SeasonType", 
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

### items.components.c11n_components.SequenceItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "allSlots", 
    "itemType", 
    "sequenceName"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### items.components.c11n_components.StatTrackerItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StatTrackerItem__prohibitedNumbers", 
    "adjustToAllowedNumber", 
    "allSlots", 
    "getProhibitedNumbers", 
    "itemType", 
    "setProhibitedNumbers", 
    "trackedStatistic"
  ], 
  "bases": [
    "items.components.c11n_components.AttachmentItem"
  ]
}

### items.components.c11n_components.StatTrackerItem.adjustToAllowedNumber

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StatTrackerItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.StatTrackerItem.getProhibitedNumbers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StatTrackerItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.StatTrackerItem.setProhibitedNumbers

- Kind: method
- Signature: (cls, prohibitedNumbers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StatTrackerItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prohibitedNumbers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.StyleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_changeableSlotTypes", 
    "_iteratePartsOutfit", 
    "_opPartsOutfit", 
    "addPartsToOutfit", 
    "allSlots", 
    "alternateItems", 
    "changePartsOutfitExceptGunInsignia", 
    "changeableSlotTypes", 
    "clearableSlotTypes", 
    "dependencies", 
    "dependenciesAncestors", 
    "hasContaineOutfitPart", 
    "hasDependent", 
    "is3D", 
    "isEditable", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionRewindEnabled", 
    "isRent", 
    "isVictim", 
    "isWithSerialNumber", 
    "itemType", 
    "itemsFilters", 
    "modelsSet", 
    "nonTankMaterials", 
    "outfits", 
    "questsProgression", 
    "removePartrsFromOutfit", 
    "rentCount", 
    "styleProgressions"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

### items.components.c11n_components.StyleItem._iteratePartsOutfit

- Kind: method
- Signature: (self, season, intCDs, removeFromOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StyleItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "intCDs", 
      "removeFromOutfit"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.StyleItem._opPartsOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StyleItem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "func", 
      "season", 
      "outfitComponent", 
      "vehicleCD", 
      "intCDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.StyleItem.addPartsToOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StyleItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "season", 
      "outfitComponent", 
      "vehicleCD", 
      "intCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.StyleItem.changePartsOutfitExceptGunInsignia

- Kind: method
- Signature: (self, season, outfitComponent, *intCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StyleItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfitComponent"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.c11n_components.StyleItem.changeableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.clearableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.hasContaineOutfitPart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.hasDependent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.is3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.isItemInstallable

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StyleItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.StyleItem.isLockedOnVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.isProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.isProgressionRewindEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.isVictim

- Kind: method
- Signature: (self, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StyleItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.StyleItem.isWithSerialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

### items.components.c11n_components.StyleItem.removePartrsFromOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.StyleItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "season", 
      "outfitComponent", 
      "vehicleCD", 
      "intCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.c11n_components.VehicleFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "match", 
    "matchVehicleType"
  ], 
  "bases": [
    "items.components.c11n_components._Filter"
  ]
}

### items.components.c11n_components.VehicleFilter.match

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.VehicleFilter.matchVehicleType

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.VehicleFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.VehicleFilterNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "levels", 
    "match", 
    "matchVehicleType", 
    "nations", 
    "tags", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components.VehicleFilterNode.match

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.VehicleFilterNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.VehicleFilterNode.matchVehicleType

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components.VehicleFilterNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._Filter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "exclude", 
    "include", 
    "match"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.c11n_components._Filter.match

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.c11n_components._Filter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._adjustProgression

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "component", 
      "vehTypeCD", 
      "item", 
      "progressionStorage", 
      "attr", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._adjustSerialNumber

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "component", 
      "style", 
      "serialNumbersStorage", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateApplyTo

- Kind: function
- Signature: (component, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateAttachment

- Kind: function
- Signature: (component, item, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "component", 
      "item", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateCamouflage

- Kind: function
- Signature: (component, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateDependencies

- Kind: function
- Signature: (outfit, usedStyle, vehDescr, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "usedStyle", 
      "vehDescr", 
      "season"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateItem

- Kind: function
- Signature: (typeName, item, season, tokens, vehType, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "typeName", 
      "item", 
      "season", 
      "tokens", 
      "vehType", 
      "styleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validatePersonalNumber

- Kind: function
- Signature: (component, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "component", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateProgression

- Kind: function
- Signature: (component, item, progressionStorage, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "component", 
      "item", 
      "progressionStorage", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateProjectionDecal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "component", 
      "item", 
      "vehDescr", 
      "usedStyle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateSerialNumber

- Kind: function
- Signature: (outfit, item, serialNumberStorage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "outfit", 
      "item", 
      "serialNumberStorage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateStyle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "componentId", 
      "typeName", 
      "itemType", 
      "component", 
      "item", 
      "baseStyle", 
      "outfit", 
      "vehDescr", 
      "baseComponents", 
      "season"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "15"
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components._validateStyleProgression

- Kind: function
- Signature: (outfit, usedStyle, progressionStorage, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "usedStyle", 
      "progressionStorage", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.adjustToAllowedStatTrackerNumber

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.bisect

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bisect(a, x[, lo[, hi]]) -> index
bisect_right(a, x[, lo[, hi]]) -> index

Return the index where to insert item x in list a, assuming a is sorted.

The return value i is such that all e in a[:i] have e <= x, and all e in
a[i:] have e > x.  So if x already appears in the list, i points just
beyond the rightmost x already there

Optional args lo (default 0) and hi (default len(a)) bound the
slice of a to be searched.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bisect(a, x[, lo[, hi]]) -> index\nbisect_right(a, x[, lo[, hi]]) -> index\n\nReturn the index where to insert item x in list a, assuming a is sorted.\n\nThe return value i is such that all e in a[:i] have e <= x, and all e in\na[i:] have e > x.  So if x already appears in the list, i points just\nbeyond the rightmost x already there\n\nOptional args lo (default 0) and hi (default len(a)) bound the\nslice of a to be searched.\n", 
    "kind": "native_callable"
  }
}

### items.components.c11n_components.constructProgression

- Kind: function
- Signature: (level=0, progress=, value=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "level", 
      "progress", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.getAvailableDecalRegions

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.getAvailablePaintRegions

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.getAvailableSlotsCount

- Kind: function
- Signature: (item, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.getItemSlotType

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.getSlotType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemType", 
      "decalType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.getVehicleAttachmentSlotParams

- Kind: function
- Signature: (vehicleDescr, vehicleSlotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "vehicleSlotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.getVehicleProjectionDecalSlotParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleDescr", 
      "vehicleSlotId", 
      "partNames"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.getVehicleSlotParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "slotTypeName", 
      "vehicleDescr", 
      "vehicleSlotId", 
      "partNames"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.isPersonalNumberAllowed

- Kind: function
- Signature: (personalNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personalNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.isVehicleHasSlots

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.components.c11n_components.lmap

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

### items.components.c11n_components.lru_cache

- Kind: function
- Signature: (maxsize=100, typed=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "maxsize", 
      "typed"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "100", 
      "False"
    ], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.partial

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

### items.components.c11n_components.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "reduce(function, sequence[, initial]) -> value\n\nApply a function of two arguments cumulatively to the items of a sequence,\nfrom left to right, so as to reduce the sequence to a single value.\nFor example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates\n((((1+2)+3)+4)+5).  If initial is present, it is placed before the items\nof the sequence in the calculation, and serves as a default when the\nsequence is empty.", 
    "kind": "native_callable"
  }
}

### items.components.c11n_components.splitIntDescr

- Kind: function
- Signature: (intDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "intDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.validateCustomizationEnabled

- Kind: function
- Signature: (gameParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gameParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.validateCustomizationTypeEnabled

- Kind: function
- Signature: (gameParams, customizationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameParams", 
      "customizationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.c11n_components.viewitems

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

### items.components.c11n_components.viewvalues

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

### items.components.c11n_components.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.c11n_components.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- items.components.c11n_components.ApplyArea — DECLARES_METHOD → items.components.c11n_components.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.components.c11n_components.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.AttachmentItem — DECLARES_PROPERTY → items.components.c11n_components.AttachmentItem.rotatable (Runtime property descriptor)
- items.components.c11n_components.AttachmentItem — DECLARES_PROPERTY → items.components.c11n_components.AttachmentItem.scalable (Runtime property descriptor)
- items.components.c11n_components.AttachmentItem — DECLARES_PROPERTY → items.components.c11n_components.AttachmentItem.scaleFactorId (Runtime property descriptor)
- items.components.c11n_components.AttachmentItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.AttachmentSize — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.AttachmentTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem._copy (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem.hasBattleEffect (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem.isHiddenInUI (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem.isProgressive (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem.isRare (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem.isUnlocked (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem.isVehicleBound (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem.makeIntDescr (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_METHOD → items.components.c11n_components.BaseCustomizationItem.matchVehicleType (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.compactDescr (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.description (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.isProgressionRewindEnabled (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.isQuestsProgression (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.isStyleOnly (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.isUnique (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.longDescriptionSpecial (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.name (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.shortDescriptionSpecial (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.userKey (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — DECLARES_PROPERTY → items.components.c11n_components.BaseCustomizationItem.userString (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.CamouflageItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.CamouflageTilingType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.CustomizationCache — DECLARES_METHOD → items.components.c11n_components.CustomizationCache.adjustProgression (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache — DECLARES_METHOD → items.components.c11n_components.CustomizationCache.adjustSerialNumber (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache — DECLARES_METHOD → items.components.c11n_components.CustomizationCache.getQuestProgressionStyles (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache — DECLARES_METHOD → items.components.c11n_components.CustomizationCache.getVictimStyles (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache — DECLARES_METHOD → items.components.c11n_components.CustomizationCache.isVehicleBound (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache — DECLARES_METHOD → items.components.c11n_components.CustomizationCache.splitByVehicleBound (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache — DECLARES_METHOD → items.components.c11n_components.CustomizationCache.validateOutfit (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.CustomizationDisplayType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.DecalItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.DecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.EDITING_STYLE_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.EditingStyleReason — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.Font — DECLARES_PROPERTY → items.components.c11n_components.Font.compactDescr (Runtime property descriptor)
- items.components.c11n_components.Font — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.InsigniaItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.ItemGroup — DECLARES_METHOD → items.components.c11n_components.ItemGroup.makeIntDescr (Runtime class dictionary)
- items.components.c11n_components.ItemGroup — DECLARES_PROPERTY → items.components.c11n_components.ItemGroup.compactDescr (Runtime property descriptor)
- items.components.c11n_components.ItemGroup — DECLARES_PROPERTY → items.components.c11n_components.ItemGroup.id (Runtime property descriptor)
- items.components.c11n_components.ItemGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ItemTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ItemsFilterNode — DECLARES_METHOD → items.components.c11n_components.ItemsFilterNode.matchItem (Runtime class dictionary)
- items.components.c11n_components.ItemsFilterNode — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ItemsFilter — DECLARES_METHOD → items.components.c11n_components.ItemsFilter.match (Runtime class dictionary)
- items.components.c11n_components.ItemsFilter — INHERITS → items.components.c11n_components._Filter (Runtime class __bases__)
- items.components.c11n_components.ModificationItem — DECLARES_METHOD → items.components.c11n_components.ModificationItem.getEffectValue (Runtime class dictionary)
- items.components.c11n_components.ModificationItem — DECLARES_METHOD → items.components.c11n_components.ModificationItem.getToggleValue (Runtime class dictionary)
- items.components.c11n_components.ModificationItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.PaintItem — DECLARES_METHOD → items.components.c11n_components.PaintItem.getAmount (Runtime class dictionary)
- items.components.c11n_components.PaintItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.PersonalNumberItem — DECLARES_METHOD → items.components.c11n_components.PersonalNumberItem.getProhibitedNumbers (Runtime class dictionary)
- items.components.c11n_components.PersonalNumberItem — DECLARES_METHOD → items.components.c11n_components.PersonalNumberItem.setProhibitedNumbers (Runtime class dictionary)
- items.components.c11n_components.PersonalNumberItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.PriceGroup — DECLARES_PROPERTY → items.components.c11n_components.PriceGroup.compactDescr (Runtime property descriptor)
- items.components.c11n_components.PriceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ProgressForCustomization — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ProjectionDecalFormTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ProjectionDecalItem — DECLARES_PROPERTY → items.components.c11n_components.ProjectionDecalItem.canBeMirroredOnlyVertically (Runtime property descriptor)
- items.components.c11n_components.ProjectionDecalItem — DECLARES_PROPERTY → items.components.c11n_components.ProjectionDecalItem.canBeMirroredVertically (Runtime property descriptor)
- items.components.c11n_components.ProjectionDecalItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.getFinishTimes (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.getGroupTokens (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.getItemsForGroup (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.getLevel (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.getTotalCount (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.getUnlockedCount (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.getUnlocks (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.isEverythingUnlocked (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.isGroupConcurrent (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.isGroupKnown (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — DECLARES_METHOD → items.components.c11n_components.QuestProgressForCustomization.iterateItems (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.SLOT_TYPE_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.SeasonType — DECLARES_METHOD → items.components.c11n_components.SeasonType.fromArenaKind (Runtime class dictionary)
- items.components.c11n_components.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.SequenceItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.c11n_components.StatTrackerItem — DECLARES_METHOD → items.components.c11n_components.StatTrackerItem.adjustToAllowedNumber (Runtime class dictionary)
- items.components.c11n_components.StatTrackerItem — DECLARES_METHOD → items.components.c11n_components.StatTrackerItem.getProhibitedNumbers (Runtime class dictionary)
- items.components.c11n_components.StatTrackerItem — DECLARES_METHOD → items.components.c11n_components.StatTrackerItem.setProhibitedNumbers (Runtime class dictionary)
- items.components.c11n_components.StatTrackerItem — INHERITS → items.components.c11n_components.AttachmentItem (Runtime class __bases__)
- items.components.c11n_components.StyleItem — DECLARES_METHOD → items.components.c11n_components.StyleItem._iteratePartsOutfit (Runtime class dictionary)
- items.components.c11n_components.StyleItem — DECLARES_METHOD → items.components.c11n_components.StyleItem._opPartsOutfit (Runtime class dictionary)
- items.components.c11n_components.StyleItem — DECLARES_METHOD → items.components.c11n_components.StyleItem.addPartsToOutfit (Runtime class dictionary)
- items.components.c11n_components.StyleItem — DECLARES_METHOD → items.components.c11n_components.StyleItem.changePartsOutfitExceptGunInsignia (Runtime class dictionary)
- items.components.c11n_components.StyleItem — DECLARES_METHOD → items.components.c11n_components.StyleItem.isItemInstallable (Runtime class dictionary)
- items.components.c11n_components.StyleItem — DECLARES_METHOD → items.components.c11n_components.StyleItem.isVictim (Runtime class dictionary)
- items.components.c11n_components.StyleItem — DECLARES_METHOD → items.components.c11n_components.StyleItem.removePartrsFromOutfit (Runtime class dictionary)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.changeableSlotTypes (Runtime property descriptor)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.clearableSlotTypes (Runtime property descriptor)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.hasContaineOutfitPart (Runtime property descriptor)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.hasDependent (Runtime property descriptor)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.is3D (Runtime property descriptor)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.isLockedOnVehicle (Runtime property descriptor)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.isProgression (Runtime property descriptor)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.isProgressionRewindEnabled (Runtime property descriptor)
- items.components.c11n_components.StyleItem — DECLARES_PROPERTY → items.components.c11n_components.StyleItem.isWithSerialNumber (Runtime property descriptor)
- items.components.c11n_components.StyleItem — INHERITS → items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.VehicleFilterNode — DECLARES_METHOD → items.components.c11n_components.VehicleFilterNode.match (Runtime class dictionary)
- items.components.c11n_components.VehicleFilterNode — DECLARES_METHOD → items.components.c11n_components.VehicleFilterNode.matchVehicleType (Runtime class dictionary)
- items.components.c11n_components.VehicleFilterNode — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.VehicleFilter — DECLARES_METHOD → items.components.c11n_components.VehicleFilter.match (Runtime class dictionary)
- items.components.c11n_components.VehicleFilter — DECLARES_METHOD → items.components.c11n_components.VehicleFilter.matchVehicleType (Runtime class dictionary)
- items.components.c11n_components.VehicleFilter — INHERITS → items.components.c11n_components._Filter (Runtime class __bases__)
- items.components.c11n_components._Filter — DECLARES_METHOD → items.components.c11n_components._Filter.match (Runtime class dictionary)
- items.components.c11n_components._Filter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.c11n_components — IMPORTS → Math (Runtime module namespace reference)
- items.components.c11n_components — IMPORTS → items (Runtime module namespace reference)
- items.components.c11n_components — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- items.components.c11n_components — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.components.c11n_components — IMPORTS → itertools (Runtime module namespace reference)
- items.components.c11n_components — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:54Z | runtime_introspection | Read-only REPL inventory: 179 symbols and 132 relationships.
