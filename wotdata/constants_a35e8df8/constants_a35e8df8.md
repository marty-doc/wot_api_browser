# constants runtime API

- Module: constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:44Z
- Symbols: 604
- Resources: 0

## Runtime symbols

### constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 570, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "ACCOUNT_FLAGS", 
    "ACCOUNT_KICK_REASONS", 
    "ACCOUNT_TYPE2", 
    "ACTION_LABEL_TO_TYPE", 
    "ACTION_TYPE", 
    "ACTION_TYPE_TO_LABEL", 
    "ACTIVE_TEST_CONFIRMATION_CONFIG", 
    "AIMING_MODE", 
    "AMMOBAY_DESTRUCTION_MODE", 
    "AOGAS_TIME", 
    "AOI", 
    "ARENA_BONUS_MASK", 
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_IDS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "ARENA_BONUS_TYPE_TO_QUEUE_TYPE", 
    "ARENA_EXT_MSG", 
    "ARENA_GAMEPLAY_IDS", 
    "ARENA_GAMEPLAY_MASK_DEFAULT", 
    "ARENA_GAMEPLAY_NAMES", 
    "ARENA_GUI_TYPE", 
    "ARENA_GUI_TYPE_LABEL", 
    "ARENA_PERIOD", 
    "ARENA_PERIOD_NAMES", 
    "ARENA_SYNC_OBJECTS", 
    "ARENA_SYNC_OBJECT_NAMES", 
    "ARENA_TYPE_XML_PATH", 
    "ARENA_UPDATE", 
    "ARTILLERY_STRIKE_ZONE_STATUS", 
    "ASSIST_TYPES", 
    "ATTACHMENTS_SET_TOKEN_PREFIX", 
    "ATTACK_REASON", 
    "ATTACK_REASONS", 
    "ATTACK_REASON_INDICES", 
    "AUTH_REALM", 
    "AUTH_TOKEN_REQUEST_TIMEOUT", 
    "AUTORELOADER_SURGE_RESTRICTION", 
    "AUTORELOADER_SURGE_STATE", 
    "AUTO_MAINTENANCE_RESULT", 
    "AUTO_MAINTENANCE_TYPE", 
    "AbilitySystemScopeNames", 
    "AcceleratorStatus", 
    "AchievementsLayoutStates", 
    "AirdropType", 
    "AreaTriggerActionType", 
    "BAN_REASON", 
    "BAN_REASONS", 
    "BAN_REASON_BY_ID", 
    "BAN_TYPE", 
    "BASE_PREM_FACTOR", 
    "BASE_TYPE", 
    "BATTLE_ACHIEVEMENTS_CONFIG", 
    "BATTLE_FEEDBACK_REASONS_AFTER_DEATH", 
    "BATTLE_LOG_MECHANIC_SHOT", 
    "BATTLE_LOG_SHELL_TYPES", 
    "BATTLE_LOG_SHELL_TYPES_MAP", 
    "BATTLE_MODE_LOCK_MASKS", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_CLAN", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_EPIC", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_EVENT", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_REGULAR", 
    "BATTLE_NOTIFIER_CONFIG", 
    "BATTLE_PROGRESS_CATEGORY", 
    "BATTLE_RESULT_WAITING_TIMEOUT", 
    "BATTLE_ROYALE_SCENE", 
    "BIN_FLAGS", 
    "BIN_FLAGS_META", 
    "BOT_DISPLAY_CLASS_NAMES", 
    "BOT_DISPLAY_STATUS", 
    "BOT_RAM_REASONS", 
    "BRANCH_TYPE_OPERATION_FOR_KAFKA", 
    "BUSTLE_FEED_STATE", 
    "BUSTLE_FEED_SWITCH_ACCESS", 
    "BattleRoyaleMode", 
    "BattleUserActions", 
    "BigWorld", 
    "BonusTypes", 
    "BotNamingConfig", 
    "BotNamingType", 
    "BuffDisplayedState", 
    "CHANCE_TO_HIT_SUFFIX_FACTOR", 
    "CHANNEL_SEARCH_RESULTS_LIMIT", 
    "CHARGE_SHOT_FLAGS", 
    "CHAT_COMMAND_FLAGS", 
    "CHAT_LOG", 
    "CHAT_MESSAGE_MAX_LENGTH", 
    "CHAT_MESSAGE_MAX_LENGTH_IN_BATTLE", 
    "CLAN_MEMBER_FLAGS", 
    "CLAN_ROLES", 
    "CLIENT_COMMAND_SOURCES", 
    "CLIENT_INACTIVITY_TIMEOUT", 
    "COMMON_ROLE", 
    "COMMON_ROLE_TO_ROLE_TYPE", 
    "COMP7_LIGHT_SCENE", 
    "COMP7_SCENE", 
    "CONCENTRATION_MODE_STATE", 
    "CONTENT_TYPE", 
    "CREDENTIALS_RESTRICTION", 
    "CREDENTIALS_RESTRICTION_SET", 
    "CREST_MOVING_DIRECTION", 
    "CREST_MOVING_STATE", 
    "CURFEW_PLAY_LIMIT", 
    "CURRENCY_TOKEN_PREFIX", 
    "CURRENT_REALM", 
    "CURRENT_REALM_IS_REGIONAL", 
    "CURRENT_SERVER_BAD_WORDS_FILTER_MODE", 
    "CUSTOMIZATION_PROGRESS_PREFIX", 
    "CUSTOM_DESTRUCTIBLE_TAGS", 
    "ClansConfig", 
    "CollisionFlags", 
    "CommendationsState", 
    "Configs", 
    "CrewContextArgs", 
    "CustomizationInvData", 
    "DAILY_PLAY_LIMIT", 
    "DAILY_QUESTS_CONFIG", 
    "DAMAGE_INFO_CODES", 
    "DAMAGE_INFO_CODES_PER_ATTACK_REASON", 
    "DAMAGE_INFO_INDICES", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DEATH_REASON_ALIVE", 
    "DEATH_ZONES", 
    "DEATH_ZONE_MASK_PATTERN", 
    "DEBUFFS_TYPES", 
    "DEFAULT_EXTERNAL_UNIT_DIVISION", 
    "DEFAULT_GUN_INDEX", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DEFAULT_HANGAR_SCENE", 
    "DEFAULT_LANGUAGE", 
    "DEFAULT_POSTMORTEM_SETTINGS", 
    "DEFAULT_QUEST_FINISH_TIME", 
    "DEFAULT_QUEST_START_TIME", 
    "DEFAULT_VECTOR_3", 
    "DEFAULT_VEHICLE_BOUNDING_RADIUS", 
    "DEMO_ACCOUNT_ATTR", 
    "DENUNCIATION", 
    "DENUNCIATIONS_PER_DAY", 
    "DESTRUCTIBLE_MATKIND", 
    "DESTR_CODES_BY_TAGS", 
    "DESTR_TAGS_BY_CODES", 
    "DEVELOPMENT_INFO", 
    "DGVehicleRepairReason", 
    "DIRECT_DETECTION_TYPE", 
    "DISTRIBUTION_PLATFORM", 
    "DOG_TAGS_CONFIG", 
    "DOSSIER_RECORD_COMBINATION_TYPE", 
    "DOSSIER_TYPE", 
    "DROWN_WARNING_LEVEL", 
    "DUALGUN_CHARGER_ACTION_TYPE", 
    "DUALGUN_CHARGER_STATUS", 
    "DUAL_ACCURACY_STATE", 
    "DUAL_GUN", 
    "DUPLET_GUN_INDEXES", 
    "DUPLET_GUN_INDEXES_TUPLE", 
    "DailyQuestDecorationMap", 
    "DailyQuestsDecorations", 
    "DailyQuestsLevels", 
    "DailyQuestsTokensPrefixes", 
    "DamageAbsorptionLabelToType", 
    "DamageAbsorptionTypeToLabel", 
    "DamageAbsorptionTypes", 
    "DamageResistanceReason", 
    "DeviceRepairMode", 
    "EMAIL_CONFIRMATION_QUEST_ID", 
    "EMAIL_CONFIRMATION_TOKEN_NAME", 
    "EMPTY_GEOMETRY_ID", 
    "ENABLE_DEBUG_DYNAMICS_INFO", 
    "ENABLE_FREE_PREMIUM_CREW", 
    "ENABLE_TKILL_BANS", 
    "ENDLESS_TOKEN_TIME", 
    "ENDLESS_TOKEN_TIME_STRING", 
    "END_OF_GAME_DAY", 
    "ENTITLEMENT_OPS", 
    "ENTITLEMENT_TO_PREM_TYPE", 
    "EPIC_ABILITY_PTS_NAME", 
    "EPIC_RANDOM_GAMEPLAY_IDS", 
    "EPIC_RANDOM_GAMEPLAY_MASK", 
    "EPIC_RANDOM_GAMEPLAY_NAMES", 
    "EPIC_RANDOM_GROUPS", 
    "EPlatoonButtonState", 
    "EQUIPMENT_COOLDOWN_MOD_SUFFIX", 
    "EQUIPMENT_ERROR_STATES", 
    "EQUIPMENT_STAGES", 
    "EQUIP_TMAN_CODE", 
    "EVENT_CLIENT_DATA", 
    "EVENT_TYPE", 
    "EnhancementsConfig", 
    "EntityCaptured", 
    "EquipSideEffect", 
    "EventPhase", 
    "ExtraShotClipStates", 
    "FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA", 
    "FALLOUT_ARENA_TYPE", 
    "FESTIVAL_SCENE", 
    "FINISH_REASON", 
    "FINISH_REASON_NAMES", 
    "FIRE_NOTIFICATION_CODES", 
    "FIRE_NOTIFICATION_INDICES", 
    "FLAG_ACTION", 
    "FLAG_SPAWN_COOLDOWN", 
    "FLAG_STATE", 
    "FLAG_TYPES", 
    "FLAG_VOLUME_RADIUS", 
    "FORCE_FINITE_SHELL_TAG", 
    "FORT_BUILDING_TYPE", 
    "FORT_BUILDING_TYPE_NAMES", 
    "FORT_ORDER_TYPE", 
    "FORT_ORDER_TYPE_NAMES", 
    "FREE_PREMIUM_CREW_LOG_EXT_PREFIX", 
    "FairplayViolationType", 
    "GAMEPLAY_NAMES_WITH_DISABLED_QUESTS", 
    "GF_RES_PROTOCOL", 
    "GIFT_TANKMAN_TOKEN_NAME", 
    "GLOBAL_MAP_DIVISION", 
    "GLOBAL_MAP_DIVISION_NAMES", 
    "GRACE_PERIOD_RESET_PERK", 
    "GROUND_TYPE_BY_NAME", 
    "GROUND_TYPE_NAME_BY_INDEX", 
    "GUN_LOCK_REASONS", 
    "GameSeasonType", 
    "GroupSkillProcessorArgs", 
    "HALF_SERVER_TICK", 
    "HANGAR_VISIBILITY_TAGS", 
    "HAS_DEV_RESOURCES", 
    "HAS_PM1_COMPLETED_TOKEN", 
    "HAS_PM2_COMPLETED_TOKEN", 
    "HAS_PM3_COMPLETED_TOKEN", 
    "HAS_PM4_COMPLETED_TOKEN", 
    "HAS_PM_BRANCH_COMPLETED_TOKEN", 
    "HEATING_ZONES_GUN_STATE", 
    "HIT_INDIRECTION", 
    "HighExplosiveImpact", 
    "ID_BY_BAN_REASON", 
    "IGR_TYPE", 
    "IMPACT_TYPES", 
    "IMPROVED_RAMMING_EFFECT_THRESHOLD", 
    "INBATTLE_CONFIGS", 
    "INFINITE_SHELL_COUNT", 
    "INFINITE_SHELL_TAG", 
    "INT_POWERS_OF_2", 
    "INT_USER_SETTINGS_KEYS", 
    "INVALID_CLIENT_STATS", 
    "INVALID_TIMESTAMP", 
    "INVITATION_STATUS", 
    "INVITATION_TYPE", 
    "INVOICE_ASSET", 
    "INVOICE_EMITTER", 
    "INVOICE_LIMITS", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CGF_DUMP", 
    "IS_CHINA", 
    "IS_CLIENT", 
    "IS_CLIENT_BUILD", 
    "IS_COMMON_ENV", 
    "IS_CT", 
    "IS_DEVELOPMENT", 
    "IS_DEVELOPMENT_BUILD", 
    "IS_DYNUPDATER", 
    "IS_EDITOR", 
    "IS_IGR_ENABLED", 
    "IS_KOREA", 
    "IS_LOAD_GLOSSARY", 
    "IS_LOOT_BOXES_ENABLED", 
    "IS_PROCESS_REPLAY", 
    "IS_RENTALS_ENABLED", 
    "IS_SANDBOX", 
    "IS_SHOW_INGAME_HELP_FIRST_TIME", 
    "IS_SHOW_SERVER_STATS", 
    "IS_SINGAPORE", 
    "IS_UE_EDITOR", 
    "IS_UNKNOWN", 
    "IS_VS_EDITOR", 
    "IS_WEB", 
    "ITEM_DEFS_PATH", 
    "InitialVehsAdditionStrategy", 
    "IntEnum", 
    "JOIN_FAILURE", 
    "JOIN_FAILURE_NAMES", 
    "KICK_REASO

### constants.ACCOUNT_ATTR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

### constants.ACCOUNT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALPHA", 
    "CBETA", 
    "OBETA"
  ], 
  "bases": []
}

### constants.ACCOUNT_KICK_REASONS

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

### constants.ACCOUNT_TYPE2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACCOUNT_TYPE_DEFAULT", 
    "ADMIN", 
    "ADMIN_250", 
    "ADMIN_500", 
    "ADMIN_750", 
    "ADMIN_MODERATOR", 
    "ADMIN_MODERATOR_250", 
    "ADMIN_MODERATOR_500", 
    "ADMIN_MODERATOR_750", 
    "AOGAS", 
    "BOOTCAMP", 
    "DEMONSTRATOR", 
    "DEMONSTRATOR_EXP", 
    "EXHIBITION", 
    "EXHIBITION_CLAN", 
    "FIRST_FLAG", 
    "LAST_FLAG", 
    "MODERATOR", 
    "MODERATOR_250", 
    "MODERATOR_500", 
    "MODERATOR_750", 
    "PLAYER_ROAMING", 
    "TOURNAMENT", 
    "getAttrs", 
    "getFlags", 
    "getPrimaryGroup", 
    "getSecondaryGroup", 
    "makeAccountType"
  ], 
  "bases": []
}

### constants.ACCOUNT_TYPE2.getAttrs

- Kind: method
- Signature: (cache, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ACCOUNT_TYPE2", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cache", 
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.ACCOUNT_TYPE2.getFlags

- Kind: method
- Signature: (type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ACCOUNT_TYPE2", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.ACCOUNT_TYPE2.getPrimaryGroup

- Kind: method
- Signature: (type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ACCOUNT_TYPE2", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.ACCOUNT_TYPE2.getSecondaryGroup

- Kind: method
- Signature: (type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ACCOUNT_TYPE2", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.ACCOUNT_TYPE2.makeAccountType

- Kind: method
- Signature: (primary, secondary, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ACCOUNT_TYPE2", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "primary", 
      "secondary", 
      "flags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.ACTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "BLOCK_AND_TAKE_DAMAGE", 
    "BLOCK_DAMAGE", 
    "DO_ARTILLERY_EQ", 
    "DO_CAPTURE_ENTITY", 
    "DO_CRIT", 
    "DO_FAR_DAMAGE", 
    "DO_GROUP_STUN", 
    "DO_HEAL_ALLY", 
    "DO_INSPIRE_ASSIST", 
    "DO_INVIS_ASSIST", 
    "DO_KILL", 
    "DO_NEAR_DAMAGE", 
    "DO_NEAR_DAMAGE_SQ", 
    "DO_OWN_DAMAGE", 
    "DO_RADIO_ASSIST", 
    "DO_SPG_DAMAGE", 
    "DO_STUN", 
    "DO_TRACK_ASSIST", 
    "DO_VISIBLE_ALL_ENEMIES", 
    "FRAG_ASSIST", 
    "SEARCH_ENEMY"
  ], 
  "bases": []
}

### constants.ACTIVE_TEST_CONFIRMATION_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.AIMING_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

### constants.AMMOBAY_DESTRUCTION_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HE_DETONATION", 
    "POWDER_BURN_OFF", 
    "POWDER_EXPLOSION"
  ], 
  "bases": []
}

### constants.AOGAS_TIME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NO_GAIN", 
    "REDUCED_GAIN", 
    "RESET"
  ], 
  "bases": []
}

### constants.AOI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CIRCULAR_AOI_MARGIN", 
    "ENABLE_MANUAL_RULES", 
    "UPDATE_INTERVAL", 
    "VEHICLE_CIRCULAR_AOI_RADIUS", 
    "VEHICLE_CIRCULAR_AOI_RADIUS_HYSTERESIS_MARGIN"
  ], 
  "bases": []
}

### constants.ARENA_BONUS_MASK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ANY", 
    "TYPE_BITS", 
    "exclude", 
    "mask", 
    "reInit"
  ], 
  "bases": []
}

### constants.ARENA_BONUS_MASK.exclude

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ARENA_BONUS_MASK", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### constants.ARENA_BONUS_MASK.mask

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ARENA_BONUS_MASK", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### constants.ARENA_BONUS_MASK.reInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ARENA_BONUS_MASK", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.ARENA_BONUS_TYPE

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

### constants.ARENA_EXT_MSG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCEPTED", 
    "ALL_JOINED", 
    "CREATED", 
    "FAILED", 
    "FINISHED", 
    "PLAYER_JOINED", 
    "PLAYER_LEFT", 
    "STARTED", 
    "UNKNOWN"
  ], 
  "bases": []
}

### constants.ARENA_GAMEPLAY_MASK_DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.ARENA_GUI_TYPE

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

### constants.ARENA_GUI_TYPE_LABEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

### constants.ARENA_PERIOD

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

### constants.ARENA_SYNC_OBJECTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BR_DEATH_ZONE", 
    "FRONT_LINE", 
    "OVERTIME", 
    "PLAYER_GROUP", 
    "PLAYER_RANK", 
    "RESPAWN", 
    "SECTOR", 
    "SMOKE"
  ], 
  "bases": []
}

### constants.ARENA_TYPE_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.ARENA_UPDATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AVATAR_READY", 
    "BASE_CAPTURED", 
    "BASE_POINTS", 
    "COMBAT_EQUIPMENT_USED", 
    "FLAG_STATE_CHANGED", 
    "FLAG_TEAMS", 
    "FOG_OF_WAR", 
    "INTERACTIVE_STATS", 
    "OWN_VEHICLE_INSIDE_RP", 
    "OWN_VEHICLE_LOCKED_FOR_RP", 
    "PERIOD", 
    "RADAR_INFO_RECEIVED", 
    "RESOURCE_POINT_STATE_CHANGED", 
    "SETTINGS", 
    "STATISTICS", 
    "SYNC_OBJECTS", 
    "SYNC_OBJECTS_DIFF", 
    "TEAM_KILLER", 
    "VEHICLE_ADDED", 
    "VEHICLE_DESCR", 
    "VEHICLE_KILLED", 
    "VEHICLE_LIST", 
    "VEHICLE_RECOVERED", 
    "VEHICLE_STATISTICS", 
    "VEHICLE_UPDATED", 
    "VIEW_POINTS"
  ], 
  "bases": []
}

### constants.ARTILLERY_STRIKE_ZONE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "INSIDE_ZONE", 
    "OUTSIDE_ZONE"
  ], 
  "bases": []
}

### constants.ASSIST_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "INSPIRE", 
    "RADIO", 
    "SMOKE", 
    "STUN", 
    "TRACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.ATTACHMENTS_SET_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attackReason"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.AUTH_REALM

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.AUTH_TOKEN_REQUEST_TIMEOUT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

### constants.AUTORELOADER_SURGE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALREADY_ACTIVE", 
    "CLIP_FULL", 
    "NO_AMMO", 
    "NO_CHARGES", 
    "NO_RESTRICTION", 
    "SHORT_RELOAD_TIME", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTopPriorityRestriction"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction

- Kind: method
- Signature: (cls, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.AUTORELOADER_SURGE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "restrictions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.AUTORELOADER_SURGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CHARGING", 
    "IN_USE", 
    "MAX_CHARGES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.AUTO_MAINTENANCE_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY_NOT_AUTO_EQUIP", 
    "DISABLED_OPTION", 
    "NOT_ENOUGH_ASSETS", 
    "NOT_PERFORMED", 
    "OK", 
    "RENT_IS_ALMOST_OVER", 
    "RENT_IS_OVER"
  ], 
  "bases": []
}

### constants.AUTO_MAINTENANCE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "EQUIP", 
    "EQUIP_BOOSTER", 
    "LOAD_AMMO", 
    "REPAIR"
  ], 
  "bases": []
}

### constants.AbilitySystemScopeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CREW", 
    "DETACHMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.AcceleratorStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BOTH", 
    "LEFT", 
    "NONE", 
    "RIGHT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.AchievementsLayoutStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AUTO", 
    "MANUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.AirdropType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BOT", 
    "BOT_CLING", 
    "LOOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.AreaTriggerActionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTER", 
    "LEAVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.BAN_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COUNTRY", 
    "OTHER", 
    "PARENTAL_CONTROL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.BAN_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACCESS_DENIED", 
    "ARENA_BAN_PREFIX", 
    "COMMUNICATION_DENIED", 
    "NONFRIEND_PRIVATE_COMMUNICATION_DENIED", 
    "PRIVATE_COMMUNICATION_DENIED", 
    "PUBLIC_COMMUNICATION_DENIED", 
    "_BATTLE_MESSAGES_BANS", 
    "_COMMUNICATION_BANS", 
    "_PRIVATE_MESSAGE_BANS", 
    "isAnyCommunicationBan", 
    "isArenaBan", 
    "isBattleMessagesBan", 
    "isPrivateMessagesBan", 
    "makeArenaBanType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.BAN_TYPE.isAnyCommunicationBan

- Kind: method
- Signature: (cls, ban)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BAN_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ban"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BAN_TYPE.isArenaBan

- Kind: method
- Signature: (cls, ban)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BAN_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ban"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BAN_TYPE.isBattleMessagesBan

- Kind: method
- Signature: (cls, ban)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BAN_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ban"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BAN_TYPE.isPrivateMessagesBan

- Kind: method
- Signature: (cls, ban)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BAN_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ban"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BAN_TYPE.makeArenaBanType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BAN_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BASE_PREM_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.BASE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SECTOR_BASE", 
    "TEAM_BASE"
  ], 
  "bases": []
}

### constants.BATTLE_ACHIEVEMENTS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.BATTLE_LOG_MECHANIC_SHOT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BUSTLE_FEED_ACTIVE", 
    "NOT_DEFINED", 
    "SHELL_SWITCHER_CHARGED", 
    "SHELL_SWITCHER_NOT_CHARGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.BATTLE_LOG_SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.BATTLE_LOG_SHELL_TYPES.getIndex

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BATTLE_LOG_SHELL_TYPES.getShellType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellDescr", 
      "withGold"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BATTLE_LOG_SHELL_TYPES.getType

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BATTLE_MODE_LOCK_MASKS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CLAN_RENTED_VEHICLE", 
    "_CLAN_RENTED_VEHICLE_FIRST_BIT", 
    "_COMMON", 
    "_COMMON_FIRST_BIT", 
    "getClanRentedVehLockMode", 
    "getCommonVehLockMode", 
    "getUnpackedVehLockMode", 
    "makeCompactVehLockMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.BATTLE_MODE_LOCK_MASKS.getClanRentedVehLockMode

- Kind: method
- Signature: (vehLockMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BATTLE_MODE_LOCK_MASKS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehLockMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BATTLE_MODE_LOCK_MASKS.getCommonVehLockMode

- Kind: method
- Signature: (vehLockMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BATTLE_MODE_LOCK_MASKS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehLockMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BATTLE_MODE_LOCK_MASKS.getUnpackedVehLockMode

- Kind: method
- Signature: (vehLockMode, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BATTLE_MODE_LOCK_MASKS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehLockMode", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BATTLE_MODE_LOCK_MASKS.makeCompactVehLockMode

- Kind: method
- Signature: (commonVehLockMode, clanRentedVehLockMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BATTLE_MODE_LOCK_MASKS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "commonVehLockMode", 
      "clanRentedVehLockMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BATTLE_NOTIFIER_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.BATTLE_PROGRESS_CATEGORY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE_MATTERS", 
    "BATTLE_PASS", 
    "CHALLENGES_MISSIONS", 
    "COMMON_QUESTS", 
    "COMP7_CUSTOMISATION_QUESTS", 
    "COMP7_WEEKLY_QUESTS", 
    "DAILY_QUESTS", 
    "HO_CHALLENGE", 
    "PERSONAL_MISSONS_3", 
    "PRESTIGE", 
    "RESEARCH_NEW_MODULES_AND_VEHICLES", 
    "WEEKLY_QUESTS", 
    "WR_RANDOM_QUESTS"
  ], 
  "bases": []
}

### constants.BATTLE_RESULT_WAITING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.BATTLE_ROYALE_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.BIN_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_binFlagNamesByVals", 
    "getBinFlagNames"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.BIN_FLAGS.getBinFlagNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BIN_FLAGS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "binFlags", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BIN_FLAGS_META

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### constants.BOT_DISPLAY_CLASS_NAMES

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

### constants.BOT_DISPLAY_STATUS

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

### constants.BRANCH_TYPE_OPERATION_FOR_KAFKA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ACTIVATE", 
    "DEACTIVATE"
  ], 
  "bases": []
}

### constants.BUSTLE_FEED_STATE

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

### constants.BUSTLE_FEED_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BUSTLE_FEED_STATE", 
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

### constants.BUSTLE_FEED_SWITCH_ACCESS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "LOCKED", 
    "fromData", 
    "isDisabled", 
    "isLocked"
  ], 
  "bases": []
}

### constants.BUSTLE_FEED_SWITCH_ACCESS.fromData

- Kind: method
- Signature: (isLocked=False, isDisabled=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "isLocked", 
      "isDisabled"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BUSTLE_FEED_SWITCH_ACCESS.isDisabled

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BUSTLE_FEED_SWITCH_ACCESS.isLocked

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.BattleRoyaleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "SOLO", 
    "SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.BattleUserActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_IGNORED", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.BonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BASE_MODIFICATION", 
    "BATTLE_BOOSTER", 
    "EQUIPMENT", 
    "EXTRA", 
    "OPTIONAL_DEVICE", 
    "PAIR_MODIFICATION", 
    "PERK", 
    "POSSIBLE", 
    "ROLE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.BotNamingConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BotNamingConfig(prefix, argTypes, argSeparator)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "argSeparator", 
    "argTypes", 
    "prefix"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### constants.BotNamingConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BotNamingConfig", 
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

### constants.BotNamingConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BotNamingConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "constants.BotNamingConfig", 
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

### constants.BotNamingConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BotNamingConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "constants.BotNamingConfig", 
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

### constants.BotNamingConfig.argSeparator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.BotNamingConfig"
}

### constants.BotNamingConfig.argTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.BotNamingConfig"
}

### constants.BotNamingConfig.prefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.BotNamingConfig"
}

### constants.BotNamingType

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

### constants.BotNamingType.parse

- Kind: method
- Signature: (cls, typeString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.BotNamingType", 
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

### constants.BuffDisplayedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "BERSERK", 
    "CONCENTRATION", 
    "EMPTY", 
    "FAST_RECHARGE", 
    "HUNTER", 
    "JUGGERNAUT", 
    "MARCH", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SNIPER", 
    "SURE_SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.CHANCE_TO_HIT_SUFFIX_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.CHANNEL_SEARCH_RESULTS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.CHARGE_SHOT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CANT_START_MASK", 
    "CHARGING", 
    "GUN_DESTROYED", 
    "GUN_DIVING", 
    "LAST_SHELL_FIRED", 
    "LOG_AS_DISABLED", 
    "MUST_CANCEL_MASK", 
    "OVERTURN", 
    "PRIVATE_MASK", 
    "PUBLIC_MASK", 
    "RELOADING", 
    "RESPAWN_MASK", 
    "SHOT_BLOCK", 
    "UNDER_PRESSURE", 
    "UNDER_WATER", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

### constants.CHAT_COMMAND_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EPIC_BATTLE_COMMANDS", 
    "FLAG_BY_NAME", 
    "NAMES"
  ], 
  "bases": []
}

### constants.CHAT_LOG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIONS", 
    "MESSAGES", 
    "NONE"
  ], 
  "bases": []
}

### constants.CHAT_MESSAGE_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.CHAT_MESSAGE_MAX_LENGTH_IN_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.CLAN_MEMBER_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.CLAN_ROLES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "FLAGS_TO_ROLES", 
    "JUNIOR", 
    "LEADER", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER", 
    "getFlagByRole", 
    "getRole"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.CLAN_ROLES.getFlagByRole

- Kind: method
- Signature: (cls, memberRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.CLAN_ROLES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "memberRole"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.CLAN_ROLES.getRole

- Kind: method
- Signature: (cls, memberFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.CLAN_ROLES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "memberFlags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.CLIENT_COMMAND_SOURCES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RANGE", 
    "RENTED_STYLE_RADIAL_MENU", 
    "UNDEFINED"
  ], 
  "bases": []
}

### constants.CLIENT_INACTIVITY_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.COMMON_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "ALL_ORDER", 
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT"
  ], 
  "bases": []
}

### constants.COMP7_LIGHT_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.COMP7_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.CONCENTRATION_MODE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DEPLOYING", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### constants.CONCENTRATION_MODE_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.CONCENTRATION_MODE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.CONTENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CEF", 
    "DEFAULT", 
    "HD_TEXTURES", 
    "INCOMPLETE", 
    "SANDBOX", 
    "SD_TEXTURES", 
    "TUTORIAL"
  ], 
  "bases": []
}

### constants.CREDENTIALS_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BASIC", 
    "CHINESE", 
    "CT", 
    "KOREA", 
    "SANDBOX"
  ], 
  "bases": []
}

### constants.CREDENTIALS_RESTRICTION_SET

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### constants.CREST_MOVING_DIRECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DOWN", 
    "UP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.CREST_MOVING_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "RUNNING_DOWN", 
    "RUNNING_UP", 
    "STOPPED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isRunning"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.CREST_MOVING_STATE.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.CREST_MOVING_STATE"
}

### constants.CURFEW_PLAY_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.CURRENCY_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.CURRENT_REALM_IS_REGIONAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.CURRENT_SERVER_BAD_WORDS_FILTER_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.CUSTOMIZATION_PROGRESS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.ClansConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLAN_SUPPLY_ENABLED", 
    "CRAFT_MACHINE_URL", 
    "NOTIFICATION_ENABLED", 
    "NOTIFICATION_START_TIME", 
    "ON_ENTER_CLAN_BONUS", 
    "QUEST_URL", 
    "SECTION_NAME", 
    "STRONGHOLD_EVENT_BATTLE_MODE", 
    "STRONGHOLD_EVENT_ENABLED", 
    "STRONGHOLD_EVENT_URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.CollisionFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.CommendationsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.CommendationsState._transitionStateOnReceive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.CommendationsState._transitionStateOnSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.CommendationsState.canSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.CommendationsState.isReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.CommendationsState"
}

### constants.CommendationsState.isSent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.CommendationsState"
}

### constants.CommendationsState.transition

- Kind: method
- Signature: (self, isSender)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.CommendationsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSender"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### constants.CrewContextArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "constants.CrewContextArgs"
  ]
}

### constants.CustomizationInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DRESSED", 
    "ITEMS", 
    "NOVELTY_DATA", 
    "OUTFITS", 
    "OUTFITS_POOL", 
    "PROGRESSION", 
    "SERIAL_NUMBERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.DAILY_PLAY_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.DAILY_QUESTS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.DAMAGE_INTERPOLATION_DIST_FIRST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.DAMAGE_INTERPOLATION_DIST_LAST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.DEATH_ZONES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SECTOR_AIRSTRIKE", 
    "SECTOR_AIRSUPPORT", 
    "SECTOR_BOMBING", 
    "STATIC"
  ], 
  "bases": []
}

### constants.DEATH_ZONE_MASK_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.DEBUFFS_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AMMOBAY", 
    "COMMANDER", 
    "DRIVER", 
    "FIRE", 
    "GUNNER1", 
    "GUNNER2", 
    "LOADER1", 
    "LOADER2", 
    "OVERTURN", 
    "RADIOMAN1", 
    "RADIOMAN2", 
    "STUN", 
    "_NAME_TO_IDX", 
    "getIdx"
  ], 
  "bases": []
}

### constants.DEBUFFS_TYPES.getIdx

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.DEBUFFS_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.DEFAULT_EXTERNAL_UNIT_DIVISION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.DEFAULT_GUN_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.DEFAULT_HANGAR_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.DEFAULT_LANGUAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.DEFAULT_QUEST_START_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.DEFAULT_VEHICLE_BOUNDING_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.DEMO_ACCOUNT_ATTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.DENUNCIATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOT", 
    "FORBIDDEN_NICK", 
    "INCORRECT_BEHAVIOR", 
    "NOT_FAIR_PLAY"
  ], 
  "bases": []
}

### constants.DENUNCIATIONS_PER_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.DESTRUCTIBLE_MATKIND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAMAGED_MAX", 
    "DAMAGED_MIN", 
    "MAX", 
    "MIN", 
    "NORMAL_MAX", 
    "NORMAL_MIN"
  ], 
  "bases": []
}

### constants.DEVELOPMENT_INFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ATTACK_RESULT", 
    "BONUSES", 
    "ENABLE_SENDING_VEH_ATTRS_TO_CLIENT", 
    "EXPLOSION_RAY", 
    "FIRE_RESULT", 
    "FRONTLINE", 
    "QUERY_RESULT", 
    "SERVER_DEBUG", 
    "VEHICLE_ATTRS", 
    "VISIBILITY"
  ], 
  "bases": []
}

### constants.DGVehicleRepairReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BASIC_REPAIR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.DIRECT_DETECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

### constants.DISTRIBUTION_PLATFORM

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHINA_360", 
    "EPIC", 
    "STEAM", 
    "WG", 
    "WIN_STORE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### constants.DOG_TAGS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.DOSSIER_RECORD_COMBINATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ADD", 
    "MAX"
  ], 
  "bases": []
}

### constants.DOSSIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### constants.DROWN_WARNING_LEVEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CAUTION", 
    "DANGER", 
    "SAFE", 
    "isDrowning"
  ], 
  "bases": []
}

### constants.DROWN_WARNING_LEVEL.isDrowning

- Kind: method
- Signature: (cls, warningLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.DROWN_WARNING_LEVEL", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "warningLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.DUALGUN_CHARGER_ACTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CANCEL", 
    "START_IMMEDIATELY", 
    "START_WITH_DELAY"
  ], 
  "bases": []
}

### constants.DUALGUN_CHARGER_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "APPLIED", 
    "BEFORE_PREPARING", 
    "CANCELED", 
    "PREPARING", 
    "UNAVAILABLE"
  ], 
  "bases": []
}

### constants.DUAL_ACCURACY_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVE", 
    "NONE", 
    "NOT_ACTIVE", 
    "toString"
  ], 
  "bases": []
}

### constants.DUAL_ACCURACY_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.DUAL_ACCURACY_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.DUAL_GUN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVE_GUN", 
    "COOLDOWNS", 
    "GUN_STATE", 
    "RELOAD_ORDER"
  ], 
  "bases": []
}

### constants.DailyQuestsDecorations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BATTLES", 
    "DAMAGE_A_MODULE", 
    "DAMAGE_TANK", 
    "DEAL_DAMAGE", 
    "DESTROY_TANK", 
    "FINISH_TOP1", 
    "FINISH_TOP3", 
    "FINISH_TOP5", 
    "FINISH_TOP7", 
    "GET_EXPERIENCE", 
    "SPOT", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.DailyQuestsLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "BONUS", 
    "DAILY", 
    "DAILY_SIMPLE", 
    "EASY", 
    "EPIC", 
    "HARD", 
    "MEDIUM", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.DailyQuestsTokensPrefixes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "QUEST_TICKET", 
    "QUEST_TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.DamageAbsorptionTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BLAST", 
    "FRAGMENTS", 
    "SPALLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.DamageResistanceReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_DAMAGE_SHIELD", 
    "LS_INVISIBILITY_BUFF", 
    "LS_MODULES_INVULNERABILITY_BUFF", 
    "LS_NITRO", 
    "NITRO", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.DeviceRepairMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NORMAL", 
    "SLOWED", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.EMAIL_CONFIRMATION_QUEST_ID

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.EMAIL_CONFIRMATION_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.EMPTY_GEOMETRY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.ENABLE_DEBUG_DYNAMICS_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.ENABLE_FREE_PREMIUM_CREW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.ENABLE_TKILL_BANS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.ENDLESS_TOKEN_TIME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.long"
}

### constants.ENDLESS_TOKEN_TIME_STRING

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.ENTITLEMENT_OPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CONSUME", 
    "CONSUME_ALL", 
    "FORCED_CONSUME", 
    "FORCED_GRANT", 
    "GRANT", 
    "GRANT_ALL"
  ], 
  "bases": []
}

### constants.EPIC_ABILITY_PTS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.EPIC_RANDOM_GAMEPLAY_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.EPIC_RANDOM_GROUPS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.EPlatoonButtonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CREATE_STATE", 
    "IN_PLATOON_STATE", 
    "SEARCHING_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### constants.EQUIPMENT_COOLDOWN_MOD_SUFFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.EQUIPMENT_ERROR_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ALREADY_ACTIVATED", 
    "CANNOT_BE_ACTIVATED", 
    "CAN_BE_ACTIVATED", 
    "GUN_TEMPERATURE_LOW", 
    "NOT_SUITABLE_LOADING_STATE", 
    "NO_DAMAGED_ENEMY_VEHICLES", 
    "VEHICLE_IS_NOT_DAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### constants.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.EQUIP_TMAN_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NO_FREE_SLOT", 
    "NO_VEHICLE", 
    "OK", 
    "VEHICLE_LOCKED"
  ], 
  "bases": []
}

### constants.EVENT_CLIENT_DATA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "ACTION_ENTITIES", 
    "ACTION_ENTITIES_REV", 
    "ACTION_REV", 
    "ANNOUNCED_ACTION_DATA", 
    "ANNOUNCED_ACTION_DATA_REV", 
    "DAILY_QUESTS", 
    "DAILY_QUESTS_REV", 
    "FALLOUT", 
    "FALLOUT_REV", 
    "FEATURES_SWITCH", 
    "FEATURES_SWITCH_REV", 
    "INGAME_EVENTS", 
    "INGAME_EVENTS_REV", 
    "NOTIFICATIONS", 
    "NOTIFICATIONS_REV", 
    "NUMBER_OF_ANNOUNCED_ACTIONS_STEPS", 
    "OFFER", 
    "OFFER_REV", 
    "PERSONAL_QUEST", 
    "PERSONAL_QUEST_REV", 
    "QUEST", 
    "QUEST_REV", 
    "REVISION", 
    "SQUAD_BONUSES", 
    "SQUAD_BONUSES_REV", 
    "WEEKLY_QUESTS", 
    "WEEKLY_QUESTS_REV"
  ], 
  "bases": []
}

### constants.EVENT_CLIENT_DATA.REVISION

- Kind: method
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.EVENT_CLIENT_DATA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "id"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### constants.EnhancementsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ENABLED", 
    "SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.EntityCaptured

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "POI_CAPTURABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.EquipSideEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AMMO_AUTO_LOADED", 
    "AMMO_AUTO_LOAD_FAILED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.EventPhase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### constants.ExtraShotClipStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EXTRA_FULL_RELOAD", 
    "FULL_RELOAD_WITH_EXTRA_TIME", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_TIME", 
    "ARENA_TYPE_ID", 
    "BAN_DURATION", 
    "COMP7_IS_QUALIFICATION", 
    "COMP7_PENALTY", 
    "IS_AFK_VIOLATION", 
    "PENALTY_TYPE", 
    "PUNISHMENT_REASON"
  ], 
  "bases": []
}

### constants.FALLOUT_ARENA_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GAMEPLAY_NAMES", 
    "fromGameplayName"
  ], 
  "bases": []
}

### constants.FALLOUT_ARENA_TYPE.fromGameplayName

- Kind: method
- Signature: (gameplayName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.FALLOUT_ARENA_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gameplayName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.FESTIVAL_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.FINISH_REASON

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

### constants.FLAG_ACTION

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

### constants.FLAG_SPAWN_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ABSORB", 
    "DROP", 
    "SOLO_ABSORB"
  ], 
  "bases": []
}

### constants.FLAG_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ABSORBED", 
    "ON_GROUND", 
    "ON_SPAWN", 
    "ON_VEHICLE", 
    "UNKNOWN", 
    "WAITING_FIRST_SPAWN"
  ], 
  "bases": []
}

### constants.FLAG_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "RANGE", 
    "SMALL"
  ], 
  "bases": []
}

### constants.FLAG_VOLUME_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.FORCE_FINITE_SHELL_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.FORT_BUILDING_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARTILLERY_SHOP", 
    "BOMBER_SHOP", 
    "FINANCIAL_DEPT", 
    "INTENDANT_SERVICE", 
    "MILITARY_ACADEMY", 
    "MILITARY_BASE", 
    "MILITARY_SHOP", 
    "OFFICE", 
    "TANKODROME", 
    "TRAINING_DEPT", 
    "TRANSPORT_DEPT", 
    "TROPHY_BRIGADE", 
    "_ALL"
  ], 
  "bases": []
}

### constants.FORT_ORDER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATED", 
    "ADDITIONAL_BRIEFING", 
    "ADDITIONAL_BRIEFING_2_0", 
    "ALL", 
    "ARTILLERY", 
    "BOMBER", 
    "COMBAT_PAYMENTS", 
    "COMBAT_PAYMENTS_2_0", 
    "COMPATIBLES", 
    "CONSUMABLES", 
    "EVACUATION", 
    "EVACUATION_EXPIRE", 
    "HEAVY_TRANSPORT", 
    "HEAVY_TRANSPORT_2_0", 
    "MILITARY_EXERCISES", 
    "MILITARY_EXERCISES_2_0", 
    "REQUISITION", 
    "REQUISITION_2_0", 
    "REQUISITION_EXPIRE", 
    "SPECIAL_MISSION", 
    "TACTICAL_TRAINING", 
    "TACTICAL_TRAINING_2_0", 
    "_EXPIRATION_TO_SOURCE", 
    "isOrderCompatible", 
    "isOrderPermanent"
  ], 
  "bases": []
}

### constants.FORT_ORDER_TYPE.isOrderCompatible

- Kind: method
- Signature: (orderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.FORT_ORDER_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "orderID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.FORT_ORDER_TYPE.isOrderPermanent

- Kind: method
- Signature: (orderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.FORT_ORDER_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "orderID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.FREE_PREMIUM_CREW_LOG_EXT_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.FairplayViolationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AFK", 
    "DESERTER", 
    "PRIORITY", 
    "SUICIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.GF_RES_PROTOCOL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.GIFT_TANKMAN_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.GLOBAL_MAP_DIVISION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ABSOLUTE", 
    "CHAMPION", 
    "MIDDLE", 
    "_ORDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.GRACE_PERIOD_RESET_PERK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.GUN_LOCK_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEATH_ZONE", 
    "NONE", 
    "OVERTURN", 
    "TELEPORTING", 
    "TURRET_ROTATOR_DESTROYED", 
    "UNDER_PRESSURE", 
    "UNDER_WATER"
  ], 
  "bases": []
}

### constants.GameSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.GroupSkillProcessorArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "baseAvgLevel", 
    "factor", 
    "skillEfficiency"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.HALF_SERVER_TICK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.HANGAR_VISIBILITY_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_BITS_DEFAULT", 
    "FIRST_BIT_RANKED", 
    "FIRST_BIT_REGIONS", 
    "IDS", 
    "LAYERS", 
    "NAMES", 
    "RANKED_TAGS", 
    "REGIONS"
  ], 
  "bases": []
}

### constants.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.HAS_PM1_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.HAS_PM2_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.HAS_PM3_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.HAS_PM4_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.HAS_PM_BRANCH_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.HEATING_ZONES_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "HIGH", 
    "IDLE", 
    "LOW", 
    "MEDIUM", 
    "toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.HEATING_ZONES_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.HEATING_ZONES_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.HIT_INDIRECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CEILING_HIT", 
    "DIRECT_HIT", 
    "HIT_BY_EXTERNAL_EXPLOSION", 
    "HIT_BY_RICOCHET", 
    "MISS"
  ], 
  "bases": []
}

### constants.HighExplosiveImpact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "ARMOR_SPALLS", 
    "BLAST_WAVE", 
    "SHELL_FRAGMENTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.IGR_TYPE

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

### constants.IMPACT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LEGACY_HE", 
    "MODERN_HE", 
    "NON_PENETRATION_DAMAGE", 
    "PENETRATION"
  ], 
  "bases": []
}

### constants.IMPROVED_RAMMING_EFFECT_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.INFINITE_SHELL_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.INFINITE_SHELL_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.INVALID_CLIENT_STATS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLIENT_DEATH", 
    "CLIENT_DRR_SCALE_CHANGED", 
    "CLIENT_FOCUS_LOST", 
    "CLIENT_GS_MAJOR_CHANGED", 
    "CLIENT_GS_MINOR_CHANGED", 
    "CLIENT_RESOLUTION_CHANGED", 
    "CLIENT_STRAIGHT_INTO_BATTLE", 
    "CLIENT_WM_CHANGED", 
    "OK"
  ], 
  "bases": []
}

### constants.INVALID_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.INVITATION_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACCEPTED", 
    "CANCELED", 
    "DECLINED", 
    "ERROR", 
    "PENDING", 
    "POSTPONED", 
    "REVOKED"
  ], 
  "bases": []
}

### constants.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "INVITATION_TYPE_FROM_ARENA_BONUS_TYPE_MAPPING", 
    "LAST_STAND", 
    "MAPBOX", 
    "RANGE", 
    "SQUAD", 
    "TYPES_WITH_EXTRA_DATA", 
    "invitationTypeFromArenaBonusType"
  ], 
  "bases": []
}

### constants.INVITATION_TYPE.invitationTypeFromArenaBonusType

- Kind: method
- Signature: (arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.INVITATION_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.INVOICE_ASSET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BPCOIN", 
    "CREDITS", 
    "CRYSTAL", 
    "DATA", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FORT_RESOURCE", 
    "FREE_XP", 
    "GOLD", 
    "PREMIUM", 
    "PURCHASE"
  ], 
  "bases": []
}

### constants.INVOICE_EMITTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTION_APPLIER", 
    "BACKYARD", 
    "CN_BUY", 
    "CN_GIFT", 
    "COMMUNITY", 
    "DEVELOPMENT", 
    "NEGATIVE", 
    "PAYMENT_SYSTEM", 
    "PORTAL", 
    "PSS", 
    "RANGE", 
    "WG", 
    "WGCW", 
    "WOTRP"
  ], 
  "bases": []
}

### constants.INVOICE_LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_PASS_POINTS", 
    "BERTHS_MAX", 
    "BLUEPRINTS_MAX", 
    "BPCOIN_MAX", 
    "CREDITS_MAX", 
    "CREW_SKINS", 
    "CRYSTAL_MAX", 
    "ENTITLEMENTS_MAX", 
    "EQUIP_COIN_MAX", 
    "EVENT_COIN_MAX", 
    "FORT_RESOURCE_MAX", 
    "FREEXP_MAX", 
    "GOLD_MAX", 
    "GOODIES_MAX", 
    "NON_PERMANENT_CUST_MAX", 
    "PERMANENT_CUST_MAX", 
    "PREMIUM_DAYS_MAX", 
    "RANKED_BONUS_BATTLES_MAX", 
    "RANKED_DAILY_BATTLES_MAX", 
    "SLOTS_MAX", 
    "TMAN_FREEXP_MAX", 
    "TMAN_SKILLS_MAX", 
    "TOKENS_MAX"
  ], 
  "bases": []
}

### constants.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_CLIENT_BUILD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_COMMON_ENV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_CT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_DEVELOPMENT_BUILD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_DYNUPDATER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_IGR_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_KOREA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_LOAD_GLOSSARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_LOOT_BOXES_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.IS_PROCESS_REPLAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_RENTALS_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_SANDBOX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_SHOW_INGAME_HELP_FIRST_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_SHOW_SERVER_STATS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_SINGAPORE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_UNKNOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.InitialVehsAdditionStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COUNTRY", 
    "REALM_AND_COUNTRY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### constants.JOIN_FAILURE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ACCOUNT_LOCK", 
    "CANNOT_CREATE", 
    "COOLDOWN", 
    "EVENT_DISABLED", 
    "FORBIDDEN_IN_THIS_REGION", 
    "NOT_ENOUGH_VEHICLES", 
    "NOT_FOUND", 
    "PRIVACY", 
    "QUEUE_FAILURE", 
    "QUEUE_FORBIDDEN", 
    "QUEUE_FULL", 
    "TEAM_IS_FULL", 
    "TIME_OUT", 
    "WRONG_ACCOUNT_TYPE", 
    "WRONG_ARENA_STATE", 
    "WRONG_ARGS", 
    "WRONG_PERIPHERY_ID", 
    "WRONG_VEHICLE", 
    "WRONG_VEHICLE_LVL"
  ], 
  "bases": []
}

### constants.KICK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_CREATION_FAILURE", 
    "AVATAR_CREATION_FAILURE", 
    "BASEAPP_CRASH", 
    "CELLAPP_CRASH", 
    "CREATOR_LEFT", 
    "FINISHED", 
    "MODE_DISABLED", 
    "PLAYERKICK", 
    "PREBATTLE_CREATION_FAILURE", 
    "SERVER_SHUT_DOWN", 
    "TIMEOUT", 
    "UNKNOWN_FAILURE", 
    "VEHICLE_CREATION_FAILURE"
  ], 
  "bases": []
}

### constants.KILL_CAM_STATUS_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALLY_SHOT", 
    "FOW_NOT_SUPPORTED", 
    "INCORRECT_SERVER_DATA", 
    "NO_SHOT", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.KillCamVehicleRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ATTACKER", 
    "VICTIM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.LEAKS_DETECTOR_MAX_EXECUTION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.LINKED_SET_UNFINISHED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.LOOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADVANCED", 
    "AIRDROP", 
    "BASIC", 
    "CORPSE", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.LivesOperationalFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ADD_LIFE", 
    "ON_DEATH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### constants.LoadoutParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "groupId", 
    "sectionName", 
    "slotIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.LocalizableBotName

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

### constants.LocalizableBotName.create

- Kind: method
- Signature: (namingType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.LocalizableBotName", 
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

### constants.LocalizableBotName.parse

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.LocalizableBotName", 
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

### constants.LootAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PICKUP_FAILED", 
    "PICKUP_STARTED", 
    "PICKUP_SUCCEEDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.LowChargeShotReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.LowChargeShotVisualState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FULL_SHOT", 
    "NONE", 
    "QUICK_SHOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.MAGNETIC_AUTO_AIM_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.MAPS_TRAINING_ENABLED_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.MAX_LOG_EXT_INFO_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.MAX_OPENED_ANOTHER_DOSSIERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.META_GAME_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.MISC_GUI_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.MODULE_NAME_SEPARATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.MapsTrainingParameters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BOTS", 
    "MAPS", 
    "MAP_REWARDS", 
    "MAP_SCENARIOS", 
    "MATCHMAKER", 
    "SCENARIOS", 
    "VEHICLES", 
    "VISUAL_SCRIPT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.MarathonConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EMPTY_PATH", 
    "FINISH_SALE_TIME", 
    "REWARD_STYLE_URL_IGB", 
    "REWARD_VEHICLE_URL", 
    "REWARD_VEHICLE_URL_IGB", 
    "URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.MinimapLayerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALERT", 
    "ALL", 
    "BASE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.ModuleKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "EXTERNAL", 
    "INTERNAL", 
    "TANKMEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.NC_CONTEXT_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DATETIME", 
    "FRACTIONAL", 
    "GOLD", 
    "INTEGRAL", 
    "LONG_DATE", 
    "LONG_TIME", 
    "NICE_NUMBER", 
    "SHORT_DATE", 
    "SHORT_TIME", 
    "STRING"
  ], 
  "bases": []
}

### constants.NC_MESSAGE_PRIORITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "ORDER"
  ], 
  "bases": []
}

### constants.NC_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BACKYARD", 
    "DEFAULT", 
    "GOLD", 
    "INFO", 
    "POLL", 
    "PREMIUM", 
    "RANGE", 
    "REFERRAL"
  ], 
  "bases": []
}

### constants.NEW_PERK_SYSTEM

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

### constants.NULL_CLUSTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.NULL_ENTITY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.OBSERVER_VEH_INVENTORY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.OBSERVER_VEH_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.OBSTACLE_KIND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CHUNK_DESTRUCTIBLE", 
    "ENTITY_DESTRUCTIBLE", 
    "SMOKE", 
    "STATIC_GAME_OBJECT"
  ], 
  "bases": []
}

### constants.OFFERS_ENABLED_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.OPTIONAL_DEVICES_USAGE_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.OVERHEAT_GAIN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CHARGE_MAX", 
    "CHARGE_MIN", 
    "DT_GAIN", 
    "DT_LOOSE", 
    "DT_PROGRESS_FULL", 
    "DT_PROGRESS_ZERO", 
    "NO_SHELL_IN_CHAMBER", 
    "NULL_STATE", 
    "STACK_GAIN", 
    "STACK_LOOSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.OVERHEAT_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IDLE", 
    "OVERHEATING", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.OVERRIDDEN_BADGE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ENHANCEMENTS_LEVEL_1", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.OVERTURN_CONDITION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HULL_PRESSURE", 
    "IGNORING_DELAY", 
    "ONBOARD_COSINE", 
    "OVERTURN_COSINE"
  ], 
  "bases": []
}

### constants.OVERTURN_WARNING_LEVEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BLOCKED", 
    "CAUTION", 
    "DANGER", 
    "SAFE", 
    "isOverturned"
  ], 
  "bases": []
}

### constants.OVERTURN_WARNING_LEVEL.isOverturned

- Kind: method
- Signature: (cls, warningLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.OVERTURN_WARNING_LEVEL", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "warningLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.PENALTY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BAN", 
    "PENALTY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### constants.PERSONAL_MISSION_2_FINAL_PAWN_COST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.PERSONAL_MISSION_2_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.PERSONAL_MISSION_FINAL_PAWN_COST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.PERSONAL_MISSION_FREE_TOKENS_LIMIT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### constants.PERSONAL_MISSION_FREE_TOKEN_EXPIRE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.long"
}

### constants.PERSONAL_MISSION_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.PERSONAL_MISSION_PAWN_COST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.PHASED_MECHANIC_STATE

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

### constants.PHASED_MECHANIC_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.PHASED_MECHANIC_STATE", 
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

### constants.PIERCING_POWER_INTERPOLATION_DIST_FIRST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.PIERCING_POWER_INTERPOLATION_DIST_LAST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.PLAYER_RANK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

### constants.PLAYER_RANK.getPlayerRankByName

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.PLAYER_RANK", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.PLAYER_SUBSCRIPTIONS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.PM_FINISHED_OPERATION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.PM_FINISHED_WITH_HONOR_OPERATION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.PM_FINISHED_WITH_HONOR_SEASON_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.POSTMORTEM_MODIFIERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEATHFREECAM", 
    "DISABLE_TANK_CYCLE", 
    "DISABLE_TANK_TARGET_FOLLOW", 
    "ENABLED_IF_NO_ALLY", 
    "FORCED_IF_NO_LIVES", 
    "KILLCAM", 
    "POSTMORTEM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.POWER_MODE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_MODES", 
    "MAX_MODE", 
    "NOT_ACTIVE", 
    "PREPARING", 
    "STATIC_MODES"
  ], 
  "bases": []
}

### constants.PREBATTLE_ACCOUNT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

### constants.PREBATTLE_CACHE_KEY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_TYPE_ID", 
    "CLUSTER_ID", 
    "COMMENT", 
    "CREATE_TIME", 
    "CREATOR", 
    "CREATOR_BADGES", 
    "CREATOR_CLAN_ABBREV", 
    "CREATOR_CLAN_DB_ID", 
    "CREATOR_DB_ID", 
    "CREATOR_IGR_TYPE", 
    "DESCRIPTION", 
    "IS_FULL", 
    "IS_OPENED", 
    "PLAYER_COUNT", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "STATE", 
    "TYPE"
  ], 
  "bases": []
}

### constants.PREBATTLE_COMMENT_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.PREBATTLE_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INSUFFICIENT_ROLE", 
    "INVALID_VEHICLE", 
    "OBSERVERS_LIMIT", 
    "ONSLAUGHT_ROSTER_LIMIT", 
    "PLAYERS_LIMIT", 
    "PROHIBITED_ARENA_TYPE", 
    "ROSTER_LIMIT"
  ], 
  "bases": []
}

### constants.PREBATTLE_INVITE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "DECLINED", 
    "EXPIRED"
  ], 
  "bases": []
}

### constants.PREBATTLE_INVITE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LEGIONARIES_NOT_ALLOWED", 
    "OK", 
    "WRONG_CLAN"
  ], 
  "bases": []
}

### constants.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.PREBATTLE_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ASSIGNMENT_1", 
    "ASSIGNMENT_1_2", 
    "ASSIGNMENT_2", 
    "CHANGE_ARENA", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_GAMEPLAYSMASK", 
    "INVITE", 
    "KICK_1", 
    "KICK_2", 
    "OPEN_CLOSE", 
    "SEE_1", 
    "SEE_2", 
    "SELF_ASSIGNMENT_1", 
    "SELF_ASSIGNMENT_2", 
    "SQUAD_CREATOR", 
    "SQUAD_DEFAULT", 
    "TEAM_READY_1", 
    "TEAM_READY_2", 
    "TRAINING_CREATOR", 
    "TRAINING_DEFAULT"
  ], 
  "bases": []
}

### constants.PREBATTLE_SEQUENCE_EVENT_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ON_ANIMATION", 
    "ON_FOCUS_CAMERA_0", 
    "ON_FOCUS_CAMERA_1", 
    "ON_FOCUS_CAMERA_2", 
    "ON_PBH_ENDS", 
    "ON_PET_HIGHLIGHT_ANIM", 
    "ON_START_PBH_STAGE"
  ], 
  "bases": []
}

### constants.PREBATTLE_START_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DIRECT", 
    "RANGE", 
    "SQUAD"
  ], 
  "bases": []
}

### constants.PREBATTLE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IDLE", 
    "IN_BATTLE", 
    "IN_QUEUE"
  ], 
  "bases": []
}

### constants.PREBATTLE_TEAM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LOCKED", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": []
}

### constants.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### constants.PREBATTLE_UPDATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "KICKED_FROM_QUEUE", 
    "PLAYER_ADDED", 
    "PLAYER_GROUP", 
    "PLAYER_REMOVED", 
    "PLAYER_ROSTER", 
    "PLAYER_STATE", 
    "PROPERTIES", 
    "PROPERTY", 
    "ROSTER", 
    "SETTING", 
    "SETTINGS", 
    "TEAM_STATES"
  ], 
  "bases": []
}

### constants.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### constants.PREMIUM_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### constants.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "premMask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.PREM_BONUS_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CREDITS", 
    "DYN_CURRENCIES", 
    "TMEN_XP", 
    "XP"
  ], 
  "bases": []
}

### constants.PRIME_GAMING_SUBSCRIPTION_PRODUCT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.PROMO_CUTOUT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "OFF", 
    "ON"
  ], 
  "bases": []
}

### constants.PROPELLANT_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHARGING", 
    "DISCHARGING", 
    "IDLE", 
    "PAUSE", 
    "STATIC_STATES", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### constants.PROPELLANT_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.PROPELLANT_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.PVE_MINIMAP_DEFAULT_ZOOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.PerkData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "constants.PerkData"
  ]
}

### constants.PlayerSatisfactionRating

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.PlayerSatisfactionRatingInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "POST_BATTLE_RESULTS", 
    "POST_MORTEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.Progress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "FAILED", 
    "START", 
    "STOP", 
    "SUCCEED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.QUEST_CODE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HANDCODED", 
    "XMLAUTOGENERATED"
  ], 
  "bases": []
}

### constants.QUEST_DATA_IDX

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ACHIEVEMENT_SETS", 
    "ALIASES", 
    "CLAN_CAMOUFLAGES", 
    "INVENTORY_SETS", 
    "IN_CLAN_SETS", 
    "IN_VARS", 
    "KILLED_CLAN_SETS", 
    "MISC", 
    "OUT_VARS", 
    "QUESTS", 
    "TOKEN2IDXS", 
    "VEHICLE_SETS"
  ], 
  "bases": []
}

### constants.QUEST_PROGRESS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_STATES", 
    "FAILED", 
    "FINISHED_STATES", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "PRELIMINARY_COMPLETED", 
    "PRELIMINARY_FAILED"
  ], 
  "bases": []
}

### constants.QUEST_RUN_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLICK", 
    "LOGIN", 
    "NAME_TO_TYPE", 
    "POSTBATTLE", 
    "POSTRANKED", 
    "RANGE", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### constants.QUEST_SOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALIAS_PREFIXES", 
    "AUTO_GENERATED", 
    "BATTLE_AND_TOKEN", 
    "DYNAMIC", 
    "STATIC"
  ], 
  "bases": []
}

### constants.QUEST_TYPE_OPERATION_FOR_KAFKA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_AFTER_REBALANCE", 
    "FAILED", 
    "RESET", 
    "START", 
    "START_PAUSE", 
    "STOP", 
    "STOP_PAUSE"
  ], 
  "bases": []
}

### constants.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### constants.RAMMING_EFFECT_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.REALM_HELPER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "toOverride", 
    "toRealm"
  ], 
  "bases": []
}

### constants.REALM_HELPER.toOverride

- Kind: method
- Signature: (realm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.REALM_HELPER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "realm"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.REALM_HELPER.toRealm

- Kind: method
- Signature: (override_code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.REALM_HELPER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "override_code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.RECHARGEABLE_NITRO_STATE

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

### constants.RECHARGEABLE_NITRO_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.RECHARGEABLE_NITRO_STATE", 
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

### constants.RENEWABLE_SUBSCRIPTION_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL_TYPES", 
    "CORE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.REPAIR_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "HEAL_CREW", 
    "HEAL_DEVICES", 
    "HEAL_VEHICLE", 
    "RELOAD_GUN", 
    "REPLENISH_AMMO", 
    "REPLENISH_EQUIP", 
    "STOP_FIRE"
  ], 
  "bases": []
}

### constants.REPAIR_POINT_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BECOME_DISABLED", 
    "BECOME_READY", 
    "CANCEL_REPAIR", 
    "COMPLETE_REPAIR", 
    "COOLDOWN", 
    "COOLDOWN_AFTER_COMPLETE", 
    "ENTER_WHILE_CD", 
    "ENTER_WHILE_FULL", 
    "LEAVE_WHILE_CD", 
    "REPAIR_STEP", 
    "RESTART_REPAIR", 
    "START_REPAIR"
  ], 
  "bases": []
}

### constants.REPAIR_POINT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COOLDOWN_VEH_INSIDE", 
    "COOLDOWN_VEH_OUTSIDE", 
    "DISABLED", 
    "FULL", 
    "READY", 
    "REPAIRING"
  ], 
  "bases": []
}

### constants.REPAIR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AUTO", 
    "KIT"
  ], 
  "bases": []
}

### constants.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

### constants.REQUEST_RATE_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "RESET_NOVELTY_MARKERS"
  ], 
  "bases": []
}

### constants.REROLL_STOP_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.RESOURCE_POINT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BLOCKED", 
    "CAPTURED", 
    "CAPTURED_LOCKED", 
    "COOLDOWN", 
    "FREE", 
    "UNKNOWN"
  ], 
  "bases": []
}

### constants.RESOURCE_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.RESTRICTION_KEY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "PAYMENT", 
    "PRIVATE_CHAT", 
    "PUBLIC_CHAT", 
    "SESSION", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.RESTRICTION_SOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ADIOS", 
    "AUTOMAGIC_SCRIPTS", 
    "BACKYARD", 
    "CLIENT", 
    "CSA", 
    "FORUM", 
    "MIGRATOR", 
    "PADRE", 
    "PAYMENT_SYSTEM", 
    "SERVER", 
    "SPA", 
    "SUPPORT", 
    "UNKNOWN", 
    "WARGAG", 
    "WGATS", 
    "WGCOMMENTS", 
    "WGPS", 
    "WGRS", 
    "XMPPCS"
  ], 
  "bases": []
}

### constants.RESTRICTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA_BAN", 
    "BAN", 
    "CHAT_BAN", 
    "CLAN", 
    "MINORS_RESTRICTION", 
    "NONE", 
    "RANGE"
  ], 
  "bases": []
}

### constants.RM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NAMES", 
    "NOT_RECOVERING", 
    "PERMANENTLY_BLOCKED_FROM_RECOVERING", 
    "RECOVERING", 
    "RECOVERING_RESPAWNING", 
    "TEMPORARILY_BLOCKED_FROM_RECOVERING", 
    "TEMPORARILY_BLOCKED_RECOVER_TRY"
  ], 
  "bases": []
}

### constants.RM_TEMPORARY_BLOCKING_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HAS_RECEIVED_DAMAGE", 
    "HAS_SHOT", 
    "NAMES"
  ], 
  "bases": []
}

### constants.ROCKET_ACCELERATION_STATE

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

### constants.ROCKET_ACCELERATION_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ROCKET_ACCELERATION_STATE", 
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

### constants.ROLES_COLLAPSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.ROLE_TYPE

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

### constants.RandomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NORMAL", 
    "UNIFORM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.ReloadRestriction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CYCLE_RELOAD", 
    "NON_CYCLIC_TAGS", 
    "OTHER_RELOAD", 
    "getBy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.ReloadRestriction.getBy

- Kind: method
- Signature: (cls, vehTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.ReloadRestriction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehTypeDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.RespawnState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RESPAWNING", 
    "VEHICLE_ALIVE", 
    "VEHICLE_DEAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.SCENARIO_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LOSE", 
    "PARTIAL", 
    "WIN"
  ], 
  "bases": []
}

### constants.SECONDARY_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### constants.SECONDARY_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SECONDARY_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SECONDS_IN_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.SECTOR_BASE_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAPTURED", 
    "COOLDOWN", 
    "ENTER", 
    "ENTER_WHILE_CD", 
    "LEAVE", 
    "LEAVE_WHILE_CD", 
    "RESUME"
  ], 
  "bases": []
}

### constants.SECTOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

### constants.SERVER_BAD_WORDS_FILTER_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ACCOUNT", 
    "CHANNEL"
  ], 
  "bases": []
}

### constants.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.SESSION_PLAY_LIMIT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.SHELL_CALIBRATION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INACTIVE", 
    "NON_PENETRATION_BONUS", 
    "PENETRATION_BONUS", 
    "READY", 
    "WAITING_RESULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.SHELL_MECHANICS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

### constants.SHELL_PARAMS_SWITCHER_MASK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MODULE_CRIT", 
    "NONE", 
    "NO_AMMO"
  ], 
  "bases": []
}

### constants.SHELL_PARAMS_SWITCHER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE_STATES_ALL", 
    "CHARGED", 
    "NOT_CHARGED", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "SWITCHING_STATES", 
    "_IDX_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### constants.SHELL_PARAMS_SWITCHER_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SHELL_PARAMS_SWITCHER_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SHELL_TRAJECTORY_EPSILON_AI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.SHELL_TRAJECTORY_EPSILON_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.SHELL_TRAJECTORY_EPSILON_SERVER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.SHOT_PREDICTION_BUFFER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.SIGHT_POINTER_COMMON_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANIMATION_DELAY", 
    "MIN_ACTIVE_DURATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.SIGHT_POINTER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "PREPARING", 
    "READY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.SPAWN_POINT_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RESPAWN", 
    "SPAWN", 
    "SPAWN_AND_RESPAWN"
  ], 
  "bases": []
}

### constants.SPA_ATTRS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANONYM_RESTRICTED", 
    "GOLFISH_BONUS_APPLIED", 
    "LOGGING_ENABLED", 
    "RSS", 
    "STEAM_ALLOW", 
    "USER_COUNTRY", 
    "toClientAttrs"
  ], 
  "bases": []
}

### constants.SPA_ATTRS.toClientAttrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SPA_ATTRS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SPECIAL_OL_FILTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.SPECIAL_VEHICLE_HEALTH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AMMO_BAY_DESTROYED", 
    "AMMO_BAY_EXPLODED", 
    "DESTR_BY_FALL_RAMMING", 
    "FUEL_EXPLODED", 
    "IS_AMMO_BAY_DESTROYED", 
    "IS_AMMO_BAY_EXPLODED", 
    "IS_DESTR_BY_FALL_RAMMING", 
    "IS_FUEL_EXPLODED", 
    "IS_TURRET_DETACHED", 
    "TURRET_DETACHED"
  ], 
  "bases": []
}

### constants.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_DESTROYED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED

- Kind: method
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SPECIAL_VEHICLE_HEALTH", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SPT_MATKIND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LEAVES", 
    "SOLID"
  ], 
  "bases": []
}

### constants.STANCE_CMD_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_NOT_STARTED", 
    "DEAD_VEHICLE", 
    "ENGINE_DESTROYED", 
    "NOT_ENOUGH_ENERGY", 
    "OK", 
    "SWITCHING_STANCE", 
    "WRONG_SOURCE_ID", 
    "WRONG_STANCE"
  ], 
  "bases": []
}

### constants.STANCE_DANCE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE_ABILITY_FIGHT", 
    "ACTIVE_ABILITY_MASK", 
    "ACTIVE_ABILITY_TURBO", 
    "ENERGY_GAIN_MASK", 
    "ENERGY_SPD_BOOSTED", 
    "ENERGY_TIMER_ON", 
    "ENGINE_DEAD", 
    "FACTOR_BONUS_MASK", 
    "STANCE_FIGHT", 
    "STANCE_MASK", 
    "STANCE_TURBO", 
    "SWITCHING_STANCE", 
    "TURBO_PASSIVE_BONUSES_MASK"
  ], 
  "bases": []
}

### constants.STANDALONE_CLUSTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.STATIONARY_RELOAD_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

### constants.STATIONARY_RELOAD_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.STATIONARY_RELOAD_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.STYLE_3D_PROGRESS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.SYS_MESSAGE_CLAN_EVENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LEFT_CLAN"
  ], 
  "bases": []
}

### constants.SYS_MESSAGE_FORT_EVENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ATTACK_PLANNED", 
    "BASE_DESTROYED", 
    "BATTLE_DELETED", 
    "BATTLE_DELETED_LEVEL", 
    "BUILDING_DAMAGED", 
    "DEFENCE_PLANNED", 
    "DEF_HOUR_ACTIVATED", 
    "DEF_HOUR_CHANGED", 
    "DEF_HOUR_SHUTDOWN", 
    "FORT_GOT_8_LEVEL", 
    "FORT_READY", 
    "OFF_DAY_ACTIVATED", 
    "ORDER_CANCELED", 
    "ORDER_COMPENSATED", 
    "PERIPHERY_CHANGED", 
    "REATTACHED_TO_BASE", 
    "RESERVE_ACTIVATED", 
    "RESERVE_EXPIRED", 
    "RESERVE_PRODUCED", 
    "RESERVE_SET", 
    "RESOURCE_SET", 
    "SPECIAL_ORDER_EXPIRED", 
    "STORAGE_OVERFLOW", 
    "VACATION_FINISHED", 
    "VACATION_STARTED"
  ], 
  "bases": []
}

### constants.ShootImpulseApplicationPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "SHOOT_POINT", 
    "VEHICLE_COM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.SkillProcessorArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_isZeroLevelActive", 
    "hasActiveTankmanForBooster", 
    "isActive", 
    "isBoostedSkill", 
    "isBoosterApplicable", 
    "isFire", 
    "isSkillActive", 
    "level", 
    "levelIncrease", 
    "skillConfig", 
    "skillsEfficiency", 
    "tankmenSkillConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.SkillProcessorArgs._isZeroLevelActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SkillProcessorArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SkillProcessorArgs.isBoosterApplicable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SkillProcessorArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SkillProcessorArgs.isSkillActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.SkillProcessorArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.SkinInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.SquadManStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EMPTY", 
    "IN_BATTLE", 
    "NOT_READY", 
    "NOT_READY_PLAYER", 
    "READY", 
    "SEARCHING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### constants.SwitchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### constants.TARGET_DESIGNATOR_STATE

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

### constants.TARGET_LOST_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "INVALID", 
    "KILLED_BY_ME", 
    "KILLED_BY_OTHERS", 
    "UNREACHABLE"
  ], 
  "bases": []
}

### constants.TEAMS_IN_ARENA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

### constants.TEAM_BASE_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BLOCKED", 
    "CAPTURED", 
    "CAPTURING", 
    "NONE"
  ], 
  "bases": []
}

### constants.TEAM_PANEL_MODE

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

### constants.TEMPERATURE_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COOLING_DELAY", 
    "COOLING_STATES", 
    "STATIC_STATES"
  ], 
  "bases": [
    "constants.TEMPERATURE_MECHANIC_STATE"
  ]
}

### constants.TEMPERATURE_MECHANIC_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COOLING", 
    "HEATING", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.TOKEN_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COOLDOWNS", 
    "SERVICE_NAMES", 
    "WGNI", 
    "WGNI_JWT", 
    "WOTB", 
    "WOTG", 
    "XMPPCS"
  ], 
  "bases": []
}

### constants.TOURNAMENT_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.TREE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.TTC_TOOLTIP_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CREW_MASTERY", 
    "EQUIPMENT", 
    "SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.TWITCH_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.TrackBreakMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SLOW", 
    "STOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.UNIT_COMMENT_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.UNIT_FINDER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "RESULTSET_SIZE"
  ], 
  "bases": []
}

### constants.UNIT_MAX_SEND_INVITES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.UNKNOWN_GUN_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.UNKNOWN_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.UNKNOWN_RESPAWN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.UNKNOWN_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.USER_ACTIVE_CHANNELS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.USER_SEARCH_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "OFFLINE", 
    "ONLINE"
  ], 
  "bases": []
}

### constants.USER_SEARCH_RESULTS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.USER_SERVER_SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "ARCADE_AIM_1", 
    "ARCADE_AIM_2", 
    "ARCADE_AIM_3", 
    "ARCADE_AIM_4", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "CONTOUR", 
    "DOG_TAGS", 
    "EULA_VERSION", 
    "GAME", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "HIDE_MARKS_ON_GUN", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "REFERRAL_PROGRAM", 
    "SENIORITY_AWARDS", 
    "SESSION_STATS", 
    "SNIPER_AIM_1", 
    "SNIPER_AIM_2", 
    "SNIPER_AIM_3", 
    "SNIPER_AIM_4", 
    "SPG_AIM", 
    "UI_STORAGE_2", 
    "VERSION", 
    "_ALL", 
    "isBattleInvitesForbidden"
  ], 
  "bases": []
}

### constants.USER_SERVER_SETTINGS.isBattleInvitesForbidden

- Kind: method
- Signature: (cls, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.USER_SERVER_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "settings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.USE_SERVER_BAD_WORDS_FILTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### constants.UpgradeProhibitionReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMBATING", 
    "DROWNING", 
    "NOT_DROWN", 
    "OVERTURNED", 
    "SETTLING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.VEHICLE_CLASS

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
  "bases": []
}

### constants.VEHICLE_FRICTION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "VFS_FINISHED", 
    "VFS_START", 
    "VFS_UPDATE", 
    "_ALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.VEHICLE_HEALTH_DECIMALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### constants.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.VEHICLE_HIT_EFFECT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "hitEffect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.VEHICLE_HIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ARMOR_WITH_ZERO_DF_NOT_PIERCED_BY_PROJECTILE", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_EXPLOSION", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_PROJECTILE", 
    "ATTACK_IS_COMPRESSION", 
    "ATTACK_IS_DIRECT_PROJECTILE", 
    "ATTACK_IS_EXTERNAL_EXPLOSION", 
    "ATTACK_IS_RICOCHET_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_EXPLOSION", 
    "CHASSIS_DAMAGED_BY_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_RAMMING", 
    "DEVICE_DAMAGED_BY_EXPLOSION", 
    "DEVICE_DAMAGED_BY_PROJECTILE", 
    "DEVICE_NOT_PIERCED_BY_PROJECTILE", 
    "DEVICE_PIERCED_BY_EXPLOSION", 
    "DEVICE_PIERCED_BY_PROJECTILE", 
    "FIRE_STARTED", 
    "GUN_DAMAGED_BY_EXPLOSION", 
    "GUN_DAMAGED_BY_PROJECTILE", 
    "HAS_DESTRUCTIBLE_TARGET", 
    "IS_ANY_DAMAGE_MASK", 
    "IS_ANY_IMPACT_MASK", 
    "IS_ANY_PIERCING_BY_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_DAMAGE_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_MASK", 
    "IS_SHELL_HIT_TO_VEHICLE_MASK", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_WITH_DAMAGE_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_EXPLOSION", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_PROJECTILE", 
    "RICOCHET", 
    "STUN_STARTED", 
    "VEHICLE_KILLED", 
    "VEHICLE_WAS_DEAD_BEFORE_ATTACK", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

### constants.VEHICLE_MIN_ABS_INITIAL_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.VEHICLE_MIN_ABS_INITIAL_SPEED_IN_KM_PER_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.VEHICLE_MIN_ABS_INITIAL_SPEED_IN_METERS_PER_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### constants.VEHICLE_MISC_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "DESTROYED_DEVICE_IS_REPAIRING", 
    "DUALGUN_CHARGER_STATE", 
    "IN_DEATH_ZONE", 
    "IS_OBSERVED_BY_ENEMY", 
    "OTHER_VEHICLE_DAMAGED_DEVICES_VISIBLE", 
    "SIEGE_MODE_STATE_CHANGED", 
    "VEHICLE_DROWN_WARNING", 
    "VEHICLE_IS_OVERTURNED", 
    "_NOT_USED"
  ], 
  "bases": []
}

### constants.VEHICLE_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

### constants.VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.VEHICLE_NO_INV_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.VEHICLE_PHYSICS_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DETAILED", 
    "STANDARD"
  ], 
  "bases": []
}

### constants.VEHICLE_PREMIUM_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.VEHICLE_SECRET_TAG

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### constants.VEHICLE_SELECTION_BLOCK_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.VEHICLE_SETTING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

### constants.VEHICLE_SIEGE_STATE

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

### constants.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.VEHICLE_SIEGE_STATE", 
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

### constants.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.VEHICLE_SIEGE_STATE", 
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

### constants.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.VEHICLE_SIEGE_STATE", 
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

### constants.VEHICLE_SPECIAL_DEATH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AMMO_BAY_EXPLOSION", 
    "NONE"
  ], 
  "bases": []
}

### constants.VEHICLE_TTC_ASPECTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "RANGE", 
    "WHEN_MOVING", 
    "WHEN_SIEGE", 
    "WHEN_STILL"
  ], 
  "bases": []
}

### constants.VEHICLE_WOT_PLUS_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.VIOLATOR_KIND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALLY", 
    "ENEMY", 
    "UNKNOWN"
  ], 
  "bases": []
}

### constants.VISIBILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MAX_RADIUS", 
    "MIN_RADIUS"
  ], 
  "bases": []
}

### constants.VOICE_CHAT_INIT_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### constants.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### constants.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.Vector2"
}

### constants.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.Vector2"
}

### constants.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.Vector2"
}

### constants.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "constants.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "constants.Vector2"
}

### constants.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "constants.Vector2"
}

### constants.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### constants.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.Vector3"
}

### constants.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.Vector3"
}

### constants.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.Vector3"
}

### constants.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.Vector3"
}

### constants.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "constants.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### constants.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "constants.Vector3"
}

### constants.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "constants.Vector3"
}

### constants.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants.Vector3"
}

### constants.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "constants.Vector3"
}

### constants.VehicleArmorTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_MASK", 
    "HULL", 
    "SCREEN", 
    "SURVEYING", 
    "TURRET", 
    "WHEELS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### constants.VehicleDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FORWARD", 
    "SIDE", 
    "UP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.VehiclePartName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "_IDX_TO_NAME", 
    "_NAME_TO_IDX", 
    "getIdx", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.VehiclePartName.getIdx

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.VehiclePartName", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.VehiclePartName.getName

- Kind: method
- Signature: (cls, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "constants.VehiclePartName", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.VehicleSelectionPlayerStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CONFIRMED", 
    "NOT_CONFIRMED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.VehicleSide

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BACK", 
    "FRONT", 
    "LEFT", 
    "RIGHT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.VehicleTurretTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CANNOT_DETACH", 
    "GUN_CARRIAGE", 
    "OSCILLATING", 
    "TURRETLESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### constants.W2GT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "STAGE1", 
    "STAGE2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.WEEKLY_PLAY_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### constants.WGC_PUBLICATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NAMES", 
    "WGC_360", 
    "WGC_PC", 
    "WGC_STEAM", 
    "WGC_UNKNOWN"
  ], 
  "bases": []
}

### constants.WGC_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLED", 
    "ERROR", 
    "LOGGEDIN", 
    "LOGIN_IN_PROGRESS", 
    "OFF", 
    "READY_TO_LOGIN", 
    "WAITING_TOKEN_1"
  ], 
  "bases": []
}

### constants.WG_GAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

### constants.WINBACK_BATTLE_TOKEN_DRAW_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MANUAL", 
    "REGULAR", 
    "SQUAD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.WIN_XP_FACTOR_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALWAYS", 
    "DAILY"
  ], 
  "bases": []
}

### constants.WheeledDashDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BACKWARD", 
    "FORWARD", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### constants.WoTPlusBonusType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ADDITIONAL_BONUSES", 
    "ATTENDANCE_REWARD", 
    "BADGES", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS_PLUS", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_DEMOUNTING", 
    "GOLD_BANK", 
    "IDLE_CREW_XP", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PRO_BOOST", 
    "SERVICE_RECORD_CUSTOMIZATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.WoTPlusDailyAttendance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CYCLE_STEPS", 
    "INITIAL_CYCLE_STEP", 
    "MAXIMUM_DISPLAYED_REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### constants.cos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cos(x)

Return the cosine of x (measured in radians).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cos(x)\n\nReturn the cosine of x (measured in radians).", 
    "kind": "native_callable"
  }
}

### constants.getArenaStartTime

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.getTimeOnArena

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### constants.lmap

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

### constants.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### constants.namedtuple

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

### constants.personalMissionFreeTokenName

- Kind: function
- Signature: (branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "branch"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### constants.radians

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

radians(x)

Convert angle x from degrees to radians.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "radians(x)\n\nConvert angle x from degrees to radians.", 
    "kind": "native_callable"
  }
}

### constants.reduce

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

### constants.timestamp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "time() -> floating point number\n\nReturn the current time in seconds since the Epoch.\nFractions of a second may be present if the system clock provides them.", 
    "kind": "native_callable"
  }
}

### constants.viewitems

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

### constants.with_metaclass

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

### constants.xrange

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

### constants.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- constants.ACCOUNT_KICK_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.ACCOUNT_TYPE2 — DECLARES_METHOD → constants.ACCOUNT_TYPE2.getAttrs (Runtime class dictionary)
- constants.ACCOUNT_TYPE2 — DECLARES_METHOD → constants.ACCOUNT_TYPE2.getFlags (Runtime class dictionary)
- constants.ACCOUNT_TYPE2 — DECLARES_METHOD → constants.ACCOUNT_TYPE2.getPrimaryGroup (Runtime class dictionary)
- constants.ACCOUNT_TYPE2 — DECLARES_METHOD → constants.ACCOUNT_TYPE2.getSecondaryGroup (Runtime class dictionary)
- constants.ACCOUNT_TYPE2 — DECLARES_METHOD → constants.ACCOUNT_TYPE2.makeAccountType (Runtime class dictionary)
- constants.ARENA_BONUS_MASK — DECLARES_METHOD → constants.ARENA_BONUS_MASK.exclude (Runtime class dictionary)
- constants.ARENA_BONUS_MASK — DECLARES_METHOD → constants.ARENA_BONUS_MASK.mask (Runtime class dictionary)
- constants.ARENA_BONUS_MASK — DECLARES_METHOD → constants.ARENA_BONUS_MASK.reInit (Runtime class dictionary)
- constants.ASSIST_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.ATTACK_REASON — DECLARES_METHOD → constants.ATTACK_REASON.getIndex (Runtime class dictionary)
- constants.ATTACK_REASON — DECLARES_METHOD → constants.ATTACK_REASON.getValue (Runtime class dictionary)
- constants.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.AUTORELOADER_SURGE_RESTRICTION — DECLARES_METHOD → constants.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction (Runtime class dictionary)
- constants.AUTORELOADER_SURGE_RESTRICTION — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.AUTORELOADER_SURGE_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.AbilitySystemScopeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.AcceleratorStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.AchievementsLayoutStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.AirdropType — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.AreaTriggerActionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.BAN_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.BAN_TYPE — DECLARES_METHOD → constants.BAN_TYPE.isAnyCommunicationBan (Runtime class dictionary)
- constants.BAN_TYPE — DECLARES_METHOD → constants.BAN_TYPE.isArenaBan (Runtime class dictionary)
- constants.BAN_TYPE — DECLARES_METHOD → constants.BAN_TYPE.isBattleMessagesBan (Runtime class dictionary)
- constants.BAN_TYPE — DECLARES_METHOD → constants.BAN_TYPE.isPrivateMessagesBan (Runtime class dictionary)
- constants.BAN_TYPE — DECLARES_METHOD → constants.BAN_TYPE.makeArenaBanType (Runtime class dictionary)
- constants.BAN_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.BATTLE_LOG_MECHANIC_SHOT — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → constants.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- constants.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → constants.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- constants.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → constants.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- constants.BATTLE_LOG_SHELL_TYPES — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.BATTLE_MODE_LOCK_MASKS — DECLARES_METHOD → constants.BATTLE_MODE_LOCK_MASKS.getClanRentedVehLockMode (Runtime class dictionary)
- constants.BATTLE_MODE_LOCK_MASKS — DECLARES_METHOD → constants.BATTLE_MODE_LOCK_MASKS.getCommonVehLockMode (Runtime class dictionary)
- constants.BATTLE_MODE_LOCK_MASKS — DECLARES_METHOD → constants.BATTLE_MODE_LOCK_MASKS.getUnpackedVehLockMode (Runtime class dictionary)
- constants.BATTLE_MODE_LOCK_MASKS — DECLARES_METHOD → constants.BATTLE_MODE_LOCK_MASKS.makeCompactVehLockMode (Runtime class dictionary)
- constants.BATTLE_MODE_LOCK_MASKS — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.BIN_FLAGS_META — INHERITS → __builtin__.type (Runtime class __bases__)
- constants.BIN_FLAGS — DECLARES_METHOD → constants.BIN_FLAGS.getBinFlagNames (Runtime class dictionary)
- constants.BIN_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.BOT_DISPLAY_CLASS_NAMES — INHERITS → enum.Enum (Runtime class __bases__)
- constants.BOT_DISPLAY_STATUS — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.BUSTLE_FEED_STATE — DECLARES_METHOD → constants.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- constants.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → constants.BUSTLE_FEED_SWITCH_ACCESS.fromData (Runtime class dictionary)
- constants.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → constants.BUSTLE_FEED_SWITCH_ACCESS.isDisabled (Runtime class dictionary)
- constants.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → constants.BUSTLE_FEED_SWITCH_ACCESS.isLocked (Runtime class dictionary)
- constants.BattleRoyaleMode — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.BattleUserActions — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.BonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.BotNamingConfig — DECLARES_METHOD → constants.BotNamingConfig._asdict (Runtime class dictionary)
- constants.BotNamingConfig — DECLARES_METHOD → constants.BotNamingConfig._make (Runtime class dictionary)
- constants.BotNamingConfig — DECLARES_METHOD → constants.BotNamingConfig._replace (Runtime class dictionary)
- constants.BotNamingConfig — DECLARES_PROPERTY → constants.BotNamingConfig.argSeparator (Runtime property descriptor)
- constants.BotNamingConfig — DECLARES_PROPERTY → constants.BotNamingConfig.argTypes (Runtime property descriptor)
- constants.BotNamingConfig — DECLARES_PROPERTY → constants.BotNamingConfig.prefix (Runtime property descriptor)
- constants.BotNamingConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- constants.BotNamingType — DECLARES_METHOD → constants.BotNamingType.parse (Runtime class dictionary)
- constants.BotNamingType — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.BuffDisplayedState — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.CHARGE_SHOT_FLAGS — INHERITS → constants.BIN_FLAGS (Runtime class __bases__)
- constants.CLAN_MEMBER_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.CLAN_ROLES — DECLARES_METHOD → constants.CLAN_ROLES.getFlagByRole (Runtime class dictionary)
- constants.CLAN_ROLES — DECLARES_METHOD → constants.CLAN_ROLES.getRole (Runtime class dictionary)
- constants.CLAN_ROLES — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.CONCENTRATION_MODE_STATE — DECLARES_METHOD → constants.CONCENTRATION_MODE_STATE.toString (Runtime class dictionary)
- constants.CREST_MOVING_DIRECTION — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.CREST_MOVING_STATE — DECLARES_PROPERTY → constants.CREST_MOVING_STATE.isRunning (Runtime property descriptor)
- constants.CREST_MOVING_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.ClansConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.CollisionFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.CommendationsState — DECLARES_METHOD → constants.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- constants.CommendationsState — DECLARES_METHOD → constants.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- constants.CommendationsState — DECLARES_METHOD → constants.CommendationsState.canSend (Runtime class dictionary)
- constants.CommendationsState — DECLARES_METHOD → constants.CommendationsState.transition (Runtime class dictionary)
- constants.CommendationsState — DECLARES_PROPERTY → constants.CommendationsState.isReceived (Runtime property descriptor)
- constants.CommendationsState — DECLARES_PROPERTY → constants.CommendationsState.isSent (Runtime property descriptor)
- constants.CommendationsState — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- constants.CrewContextArgs — INHERITS → constants.CrewContextArgs (Runtime class __bases__)
- constants.CustomizationInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.DEBUFFS_TYPES — DECLARES_METHOD → constants.DEBUFFS_TYPES.getIdx (Runtime class dictionary)
- constants.DGVehicleRepairReason — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.DISTRIBUTION_PLATFORM — INHERITS → enum.Enum (Runtime class __bases__)
- constants.DROWN_WARNING_LEVEL — DECLARES_METHOD → constants.DROWN_WARNING_LEVEL.isDrowning (Runtime class dictionary)
- constants.DUAL_ACCURACY_STATE — DECLARES_METHOD → constants.DUAL_ACCURACY_STATE.toString (Runtime class dictionary)
- constants.DailyQuestsDecorations — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.DailyQuestsLevels — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.DailyQuestsTokensPrefixes — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.DamageAbsorptionTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.DamageResistanceReason — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.DeviceRepairMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.EPlatoonButtonState — INHERITS → enum.Enum (Runtime class __bases__)
- constants.EQUIPMENT_ERROR_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.EQUIPMENT_STAGES — DECLARES_METHOD → constants.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- constants.EVENT_CLIENT_DATA — DECLARES_METHOD → constants.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- constants.EnhancementsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.EntityCaptured — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.EquipSideEffect — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.EventPhase — INHERITS → enum.Enum (Runtime class __bases__)
- constants.ExtraShotClipStates — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.FALLOUT_ARENA_TYPE — DECLARES_METHOD → constants.FALLOUT_ARENA_TYPE.fromGameplayName (Runtime class dictionary)
- constants.FORT_ORDER_TYPE — DECLARES_METHOD → constants.FORT_ORDER_TYPE.isOrderCompatible (Runtime class dictionary)
- constants.FORT_ORDER_TYPE — DECLARES_METHOD → constants.FORT_ORDER_TYPE.isOrderPermanent (Runtime class dictionary)
- constants.FairplayViolationType — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.GF_RES_PROTOCOL — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.GLOBAL_MAP_DIVISION — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.GameSeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.GroupSkillProcessorArgs — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.HEATING_ZONES_GUN_STATE — DECLARES_METHOD → constants.HEATING_ZONES_GUN_STATE.toString (Runtime class dictionary)
- constants.HEATING_ZONES_GUN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.HighExplosiveImpact — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.INVITATION_TYPE — DECLARES_METHOD → constants.INVITATION_TYPE.invitationTypeFromArenaBonusType (Runtime class dictionary)
- constants.InitialVehsAdditionStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- constants.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- constants.KILL_CAM_STATUS_CODE — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.KillCamVehicleRole — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.LOOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.LivesOperationalFlag — INHERITS → enum.Enum (Runtime class __bases__)
- constants.LoadoutParams — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.LocalizableBotName — DECLARES_METHOD → constants.LocalizableBotName.create (Runtime class dictionary)
- constants.LocalizableBotName — DECLARES_METHOD → constants.LocalizableBotName.parse (Runtime class dictionary)
- constants.LocalizableBotName — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.LootAction — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.LowChargeShotReloadingState — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.LowChargeShotVisualState — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.MapsTrainingParameters — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.MarathonConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.MinimapLayerType — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.ModuleKind — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.OVERHEAT_GAIN_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.OVERHEAT_GUN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.OVERRIDDEN_BADGE — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.OVERTURN_WARNING_LEVEL — DECLARES_METHOD → constants.OVERTURN_WARNING_LEVEL.isOverturned (Runtime class dictionary)
- constants.PENALTY_TYPES — INHERITS → enum.Enum (Runtime class __bases__)
- constants.PHASED_MECHANIC_STATE — DECLARES_METHOD → constants.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- constants.PLAYER_RANK — DECLARES_METHOD → constants.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- constants.POSTMORTEM_MODIFIERS — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.PREMIUM_TYPE — DECLARES_METHOD → constants.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- constants.PREMIUM_TYPE — DECLARES_METHOD → constants.PREMIUM_TYPE.initialData (Runtime class dictionary)
- constants.PROPELLANT_GUN_STATE — DECLARES_METHOD → constants.PROPELLANT_GUN_STATE.toString (Runtime class dictionary)
- constants.PerkData — INHERITS → constants.PerkData (Runtime class __bases__)
- constants.PlayerSatisfactionRatingInterface — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.PlayerSatisfactionRating — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.Progress — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.REALM_HELPER — DECLARES_METHOD → constants.REALM_HELPER.toOverride (Runtime class dictionary)
- constants.REALM_HELPER — DECLARES_METHOD → constants.REALM_HELPER.toRealm (Runtime class dictionary)
- constants.RECHARGEABLE_NITRO_STATE — DECLARES_METHOD → constants.RECHARGEABLE_NITRO_STATE.toString (Runtime class dictionary)
- constants.RENEWABLE_SUBSCRIPTION_ENTITLEMENTS — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.RESTRICTION_KEY — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.ROCKET_ACCELERATION_STATE — DECLARES_METHOD → constants.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)
- constants.RandomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.ReloadRestriction — DECLARES_METHOD → constants.ReloadRestriction.getBy (Runtime class dictionary)
- constants.ReloadRestriction — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.RespawnState — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.SECONDARY_GUN_STATE — DECLARES_METHOD → constants.SECONDARY_GUN_STATE.toString (Runtime class dictionary)
- constants.SHELL_CALIBRATION_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.SHELL_PARAMS_SWITCHER_STATE — DECLARES_METHOD → constants.SHELL_PARAMS_SWITCHER_STATE.toString (Runtime class dictionary)
- constants.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.SIGHT_POINTER_COMMON_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.SIGHT_POINTER_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.SPA_ATTRS — DECLARES_METHOD → constants.SPA_ATTRS.toClientAttrs (Runtime class dictionary)
- constants.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → constants.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_DESTROYED (Runtime class dictionary)
- constants.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → constants.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED (Runtime class dictionary)
- constants.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → constants.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING (Runtime class dictionary)
- constants.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → constants.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED (Runtime class dictionary)
- constants.SPECIAL_VEHICLE_HEALTH — DECLARES_METHOD → constants.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED (Runtime class dictionary)
- constants.STATIONARY_RELOAD_STATE — DECLARES_METHOD → constants.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- constants.ShootImpulseApplicationPoint — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.SkillProcessorArgs — DECLARES_METHOD → constants.SkillProcessorArgs._isZeroLevelActive (Runtime class dictionary)
- constants.SkillProcessorArgs — DECLARES_METHOD → constants.SkillProcessorArgs.isBoosterApplicable (Runtime class dictionary)
- constants.SkillProcessorArgs — DECLARES_METHOD → constants.SkillProcessorArgs.isSkillActive (Runtime class dictionary)
- constants.SkillProcessorArgs — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.SkinInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.SquadManStates — INHERITS → enum.Enum (Runtime class __bases__)
- constants.SwitchState — INHERITS → enum.Enum (Runtime class __bases__)
- constants.TEAM_PANEL_MODE — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.TEMPERATURE_GUN_STATE — INHERITS → constants.TEMPERATURE_MECHANIC_STATE (Runtime class __bases__)
- constants.TEMPERATURE_MECHANIC_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.TTC_TOOLTIP_SECTIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.TrackBreakMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.USER_SERVER_SETTINGS — DECLARES_METHOD → constants.USER_SERVER_SETTINGS.isBattleInvitesForbidden (Runtime class dictionary)
- constants.UpgradeProhibitionReason — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.VEHICLE_FRICTION_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.VEHICLE_HIT_EFFECT — DECLARES_METHOD → constants.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- constants.VEHICLE_HIT_FLAGS — INHERITS → constants.BIN_FLAGS (Runtime class __bases__)
- constants.VEHICLE_SIEGE_STATE — DECLARES_METHOD → constants.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- constants.VEHICLE_SIEGE_STATE — DECLARES_METHOD → constants.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- constants.VEHICLE_SIEGE_STATE — DECLARES_METHOD → constants.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.angle (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.cross2D (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.distSqrTo (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.distTo (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.dot (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.flatDistSqrTo (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.flatDistTo (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.getVector (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.isFinite (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.list (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.normalise (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.scale (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.set (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.setPitchYaw (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.setVector (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.signedAngle (Runtime class dictionary)
- constants.Vector2 — DECLARES_METHOD → constants.Vector2.tuple (Runtime class dictionary)
- constants.Vector2 — DECLARES_PROPERTY → constants.Vector2.isReference (Runtime property descriptor)
- constants.Vector2 — DECLARES_PROPERTY → constants.Vector2.length (Runtime property descriptor)
- constants.Vector2 — DECLARES_PROPERTY → constants.Vector2.lengthSquared (Runtime property descriptor)
- constants.Vector2 — DECLARES_PROPERTY → constants.Vector2.x (Runtime property descriptor)
- constants.Vector2 — DECLARES_PROPERTY → constants.Vector2.y (Runtime property descriptor)
- constants.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.angle (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.cross2D (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.distSqrTo (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.distTo (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.dot (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.flatDistSqrTo (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.flatDistTo (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.getVector (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.isFinite (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.isZero (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.list (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.normalise (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.scale (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.set (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.setPitchYaw (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.setVector (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.signedAngle (Runtime class dictionary)
- constants.Vector3 — DECLARES_METHOD → constants.Vector3.tuple (Runtime class dictionary)
- constants.Vector3 — DECLARES_PROPERTY → constants.Vector3.isReference (Runtime property descriptor)
- constants.Vector3 — DECLARES_PROPERTY → constants.Vector3.length (Runtime property descriptor)
- constants.Vector3 — DECLARES_PROPERTY → constants.Vector3.lengthSquared (Runtime property descriptor)
- constants.Vector3 — DECLARES_PROPERTY → constants.Vector3.pitch (Runtime property descriptor)
- constants.Vector3 — DECLARES_PROPERTY → constants.Vector3.x (Runtime property descriptor)
- constants.Vector3 — DECLARES_PROPERTY → constants.Vector3.y (Runtime property descriptor)
- constants.Vector3 — DECLARES_PROPERTY → constants.Vector3.yaw (Runtime property descriptor)
- constants.Vector3 — DECLARES_PROPERTY → constants.Vector3.z (Runtime property descriptor)
- constants.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- constants.VehicleArmorTags — INHERITS → __builtin__.str (Runtime class __bases__)
- constants.VehicleArmorTags — INHERITS → enum.Enum (Runtime class __bases__)
- constants.VehicleDirection — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.VehiclePartName — DECLARES_METHOD → constants.VehiclePartName.getIdx (Runtime class dictionary)
- constants.VehiclePartName — DECLARES_METHOD → constants.VehiclePartName.getName (Runtime class dictionary)
- constants.VehiclePartName — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.VehicleSelectionPlayerStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.VehicleSide — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.VehicleTurretTags — INHERITS → __builtin__.str (Runtime class __bases__)
- constants.VehicleTurretTags — INHERITS → enum.Enum (Runtime class __bases__)
- constants.W2GT_STAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.WINBACK_BATTLE_TOKEN_DRAW_REASON — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.WheeledDashDirection — INHERITS → enum.IntEnum (Runtime class __bases__)
- constants.WoTPlusBonusType — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.WoTPlusDailyAttendance — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- constants.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- constants — IMPORTS → BigWorld (Runtime module namespace reference)
- constants — IMPORTS → ResMgr (Runtime module namespace reference)
- constants — IMPORTS → calendar (Runtime module namespace reference)
- constants — IMPORTS → enum (Runtime module namespace reference)
- constants — IMPORTS → time (Runtime module namespace reference)
- constants — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:44Z | runtime_introspection | Read-only REPL inventory: 604 symbols and 266 relationships.
