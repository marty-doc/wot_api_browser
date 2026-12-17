# helpers.server_settings runtime API

- Module: helpers.server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:52Z
- Symbols: 689
- Resources: 0

## Runtime symbols

### helpers.server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 139, 
  "attribute_names": [
    "Achievements20GeneralConfig", 
    "BATTLE_NOTIFIER_CONFIG", 
    "BATTLE_PASS_CONFIG_NAME", 
    "BONUS_CAPS", 
    "BattleModifiers", 
    "BattleParams", 
    "BattlePassConfig", 
    "BattleRoyaleConfig", 
    "BonusCapsConst", 
    "ChallengesConfig", 
    "ClansConfig", 
    "ClientReqStrategy", 
    "CollectionsConfig", 
    "CollectorVehicleConsts", 
    "Configs", 
    "DAILY_QUESTS_CONFIG", 
    "DOG_TAGS_CONFIG", 
    "EasyTankEquipConfig", 
    "EpicGameConfig", 
    "Event", 
    "FEATURE_BY_GROUP_ID", 
    "GUI_SETTINGS", 
    "GiftEventConfig", 
    "GiftEventID", 
    "GiftEventState", 
    "GiftSystemConfig", 
    "IngameTournamentType", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "LOOTBOX_SYSTEM_CONFIG", 
    "LiveOpsWebEventsConfig", 
    "LootBoxSystemEventConfig", 
    "LootBoxesTooltipConfig", 
    "LuiRuleTypes", 
    "MAGNETIC_AUTO_AIM_CONFIG", 
    "MISC_GUI_SETTINGS", 
    "ModifiersContext", 
    "OPTIONAL_DEVICES_USAGE_CONFIG", 
    "PETS_SYSTEM_CONFIG", 
    "PLAYER_SUBSCRIPTIONS_CONFIG", 
    "PM_SWITCHES", 
    "PREBATTLE_TYPE_TO_UNIT_ASSEMBLER", 
    "PeripheryRoutingConfig", 
    "PersonalReservesConfig", 
    "PetBonusConfig", 
    "PetConfig", 
    "PetEventConfig", 
    "PetGeneralConfig", 
    "PetPromoConfig", 
    "PetSynergyConfig", 
    "PetSystemServerSettings", 
    "PlayLimitsConfig", 
    "PreModerationConfig", 
    "PremiumConfigs", 
    "PrestigeConfig", 
    "PrestigeMilestonesConfig", 
    "ROLESLOT_FEATURE", 
    "RankedBattlesConfig", 
    "ReferralProgramConfig", 
    "ReprInjector", 
    "RoamingSettings", 
    "SM_TYPE", 
    "SYSTEM_MESSAGES", 
    "SeniorityAwardsConfig", 
    "ServerSettings", 
    "SoftException", 
    "SwitchState", 
    "SystemMessages", 
    "TELECOM_RENTALS_CONFIG", 
    "TOURNAMENT_CONFIG", 
    "TRADE_IN_CONFIG_NAME", 
    "UNIT_ASSEMBLER_IMPL_TO_CONFIG", 
    "VehiclePostProgressionConfig", 
    "WinbackConfig", 
    "_ABFeatureTestConfig", 
    "_AdvancedAchievementsConfig", 
    "_BattleMattersConfig", 
    "_BlueprintsConfig", 
    "_BlueprintsConvertSaleConfig", 
    "_BwHallOfFame", 
    "_BwProductCatalog", 
    "_BwShop", 
    "_CLAN_EMBLEMS_SIZE_MAPPING", 
    "_ClanProfile", 
    "_ESportCurrentSeason", 
    "_EULA", 
    "_EpicMetaGameConfig", 
    "_EventBattlesConfig", 
    "_ExchangeRatesConfig", 
    "_FileServerSettings", 
    "_FrontlineSettings", 
    "_IngameTournamentConfig", 
    "_IngameTournamentConfigByTournamentType", 
    "_IngameTournamentShopConfig", 
    "_IngameTournamentShowmatchConfig", 
    "_LimitedUIConfig", 
    "_LootBoxSystemConfig", 
    "_MapboxConfig", 
    "_PreBattleHighlightsConfig", 
    "_ProgressiveReward", 
    "_ReactiveCommunicationConfig", 
    "_RegionalSettings", 
    "_ServerInfo", 
    "_SpgRedesignFeatures", 
    "_SquadPremiumBonus", 
    "_SteamShadeConfig", 
    "_StrongholdSettings", 
    "_TelecomConfig", 
    "_TournamentSettings", 
    "_UILogging", 
    "_UnitAssemblerConfig", 
    "_W2GTConfig", 
    "_Wgcg", 
    "_Wgnp", 
    "_crystalRewardConfigSection", 
    "_crystalRewardInfo", 
    "_crystalRewardsConfig", 
    "_logger", 
    "absolute_import", 
    "chain", 
    "constants", 
    "copy", 
    "functools", 
    "getSchemaManager", 
    "listvalues", 
    "logging", 
    "makeTupleByDict", 
    "namedtuple", 
    "pet_constants", 
    "post_progression_common", 
    "serverSettingsChangeListener", 
    "settingsBlock", 
    "time_utils", 
    "typing", 
    "unicode", 
    "updateDict", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### helpers.server_settings.Achievements20GeneralConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_config", 
    "_getAutoGeneratingRules", 
    "_getLayout", 
    "getAutoGeneratingExtraRules", 
    "getAutoGeneratingMainRules", 
    "getLayoutLength", 
    "getManualRules", 
    "getRequiredCountOfBattles", 
    "getStagesOfWTR", 
    "isLayoutEnabled", 
    "isLogSettingLayoutEnabled", 
    "isSummaryEnabled", 
    "isWTREnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.Achievements20GeneralConfig._getAutoGeneratingRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.getAutoGeneratingExtraRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.getAutoGeneratingMainRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.getLayoutLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.getManualRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.getRequiredCountOfBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.getStagesOfWTR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.isLayoutEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.isLogSettingLayoutEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.isSummaryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Achievements20GeneralConfig.isWTREnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Achievements20GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/Achievements20GeneralConfig.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BATTLE_NOTIFIER_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.BATTLE_PASS_CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.BONUS_CAPS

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

### helpers.server_settings.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BONUS_CAPS", 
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

### helpers.server_settings.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BONUS_CAPS", 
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

### helpers.server_settings.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BONUS_CAPS", 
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

### helpers.server_settings.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BONUS_CAPS", 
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

### helpers.server_settings.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BONUS_CAPS", 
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

### helpers.server_settings.BattleModifiers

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

### helpers.server_settings.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleModifiers", 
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

### helpers.server_settings.BattleParams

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

### helpers.server_settings.BattlePassConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "REWARD_IDX", 
    "TAGS_IDX", 
    "bonusPointsList", 
    "capBonus", 
    "capBonusForVehTypeCompDescr", 
    "capBonusList", 
    "chapters", 
    "currentCollectionId", 
    "finalOfferTime", 
    "getAllRegularChaptersStarterPack", 
    "getAvailableStyles", 
    "getBattlePassCost", 
    "getChapter", 
    "getChapterBorders", 
    "getChapterExpireTimestamp", 
    "getChapterIDs", 
    "getChapterLevels", 
    "getChapterRewards", 
    "getChapterStarterPack", 
    "getChapterStyleID", 
    "getExtraChapterIds", 
    "getFreeReward", 
    "getMainChapterIds", 
    "getMaxChapterLevel", 
    "getMaxChapterPoints", 
    "getPaidReward", 
    "getRegularChapterIds", 
    "getRewardByMask", 
    "getRewardByType", 
    "getRewardTypes", 
    "getSeasonRewards", 
    "getSpecialVehicles", 
    "getSpecialVehiclesByGameMode", 
    "getTags", 
    "getTankmenScreens", 
    "isActive", 
    "isBuyingAllowed", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isPaused", 
    "isPostProgressionPresent", 
    "isRegularChapter", 
    "isSeasonTimeOver", 
    "isSpecialVehicle", 
    "iterRewardRanges", 
    "mode", 
    "points", 
    "postProgressionChapterID", 
    "postProgressionCycleLength", 
    "seasonFinish", 
    "seasonID", 
    "seasonNum", 
    "seasonStart", 
    "vehCDCaps", 
    "vehLevelCaps", 
    "vehicleCapacity", 
    "vehicleContribution"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.BattlePassConfig.bonusPointsList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "isWinner", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "1"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.capBonus

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.capBonusForVehTypeCompDescr

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.capBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.chapters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.currentCollectionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.finalOfferTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.getAllRegularChaptersStarterPack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getAvailableStyles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getChapterBorders

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getChapterExpireTimestamp

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getChapterLevels

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getChapterRewards

- Kind: method
- Signature: (self, chapterID, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "rewardType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getChapterStyleID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getExtraChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getFreeReward

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getMainChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getMaxChapterLevel

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getMaxChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getPaidReward

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getRegularChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getRewardByMask

- Kind: method
- Signature: (self, chapterID, level, rewardMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level", 
      "rewardMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getRewardByType

- Kind: method
- Signature: (self, chapterID, level, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level", 
      "rewardType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getSeasonRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getSpecialVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getSpecialVehiclesByGameMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getTags

- Kind: method
- Signature: (self, chapterID, level, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level", 
      "rewardType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isActive

- Kind: method
- Signature: (self, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isBuyingAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isGameModeEnabled

- Kind: method
- Signature: (self, gameMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isHoliday

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isPostProgressionPresent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.isRegularChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isSeasonTimeOver

- Kind: method
- Signature: (self, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.isSpecialVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.iterRewardRanges

- Kind: method
- Signature: (prevLvl, newLvl, rewardMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prevLvl", 
      "newLvl", 
      "rewardMask"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.postProgressionChapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.postProgressionCycleLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.seasonFinish

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.seasonID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.seasonNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.seasonStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.vehCDCaps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.vehLevelCaps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.BattlePassConfig"
}

### helpers.server_settings.BattlePassConfig.vehicleCapacity

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattlePassConfig.vehicleContribution

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattleRoyaleConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleRoyaleConfig__packStpCoinAwardConfig", 
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.BattleRoyaleConfig"
  ]
}

### helpers.server_settings.BattleRoyaleConfig._BattleRoyaleConfig__packStpCoinAwardConfig

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleRoyaleConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattleRoyaleConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleRoyaleConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattleRoyaleConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleRoyaleConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BattleRoyaleConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.BattleRoyaleConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.BonusCapsConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.ChallengesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "challengesConfigs", 
    "challengesIDs", 
    "enabledChallengesIDs", 
    "getChallengeConfig", 
    "isEnabled", 
    "specialChallengesIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.ChallengesConfig.challengesConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

### helpers.server_settings.ChallengesConfig.challengesIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

### helpers.server_settings.ChallengesConfig.enabledChallengesIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

### helpers.server_settings.ChallengesConfig.getChallengeConfig

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ChallengesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ChallengesConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

### helpers.server_settings.ChallengesConfig.specialChallengesIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

### helpers.server_settings.ClansConfig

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

### helpers.server_settings.ClientReqStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "AUTO", 
    "DEMAND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.CollectionsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CollectionsConfig__packCollectionConfigs", 
    "_CollectionsConfig__rawData", 
    "getCollection", 
    "getRawData", 
    "replace"
  ], 
  "bases": [
    "collections_common.CollectionsConfig"
  ]
}

### helpers.server_settings.CollectionsConfig._CollectionsConfig__packCollectionConfigs

- Kind: method
- Signature: (cls, dataToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.CollectionsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dataToUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.CollectionsConfig.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.CollectionsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.CollectionsConfig.getRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.CollectionsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.CollectionsConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.CollectionsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.CollectorVehicleConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.Configs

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

### helpers.server_settings.DAILY_QUESTS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.DOG_TAGS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.EasyTankEquipConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.EasyTankEquipConfig"
  ]
}

### helpers.server_settings.EasyTankEquipConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.EasyTankEquipConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.EasyTankEquipConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.EasyTankEquipConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.EpicGameConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.EpicGameConfig"
  ]
}

### helpers.server_settings.EpicGameConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.EpicGameConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.EpicGameConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.EpicGameConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.EpicGameConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.EpicGameConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### helpers.server_settings.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.GUI_SETTINGS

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

### helpers.server_settings.GiftEventConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults", 
    "isDisabled", 
    "isEnabled", 
    "isSuspended"
  ], 
  "bases": [
    "helpers.server_settings._GiftEventConfig"
  ]
}

### helpers.server_settings.GiftEventConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.GiftEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.GiftEventConfig.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.GiftEventConfig"
}

### helpers.server_settings.GiftEventConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.GiftEventConfig"
}

### helpers.server_settings.GiftEventConfig.isSuspended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.GiftEventConfig"
}

### helpers.server_settings.GiftEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "DEV_TEST", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.GiftEventState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.GiftSystemConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GiftSystemConfig__getItemToEventMap", 
    "_GiftSystemConfig__packEventConfigs", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._GiftSystemConfig"
  ]
}

### helpers.server_settings.GiftSystemConfig._GiftSystemConfig__getItemToEventMap

- Kind: method
- Signature: (cls, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.GiftSystemConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "events"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.GiftSystemConfig._GiftSystemConfig__packEventConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.GiftSystemConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.GiftSystemConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.GiftSystemConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.GiftSystemConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.GiftSystemConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.IngameTournamentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "OLS", 
    "WCI", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### helpers.server_settings.LOG_DEBUG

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

### helpers.server_settings.LOG_NOTE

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
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.server_settings.LOOTBOX_SYSTEM_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.LiveOpsWebEventsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.LiveOpsWebEventsConfig"
  ]
}

### helpers.server_settings.LiveOpsWebEventsConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.LiveOpsWebEventsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.LiveOpsWebEventsConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.LiveOpsWebEventsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.LiveOpsWebEventsConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.LiveOpsWebEventsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.LootBoxSystemEventConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getActiveTime"
  ], 
  "bases": [
    "helpers.server_settings._LootBoxSystemEventConfig"
  ]
}

### helpers.server_settings.LootBoxSystemEventConfig.getActiveTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.LootBoxSystemEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.LootBoxesTooltipConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.LootBoxesTooltipConfig"
  ]
}

### helpers.server_settings.LootBoxesTooltipConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.LootBoxesTooltipConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.LootBoxesTooltipConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.LootBoxesTooltipConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.LuiRuleTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMON", 
    "NOVICE", 
    "PERMANENT", 
    "VERSIONED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### helpers.server_settings.MAGNETIC_AUTO_AIM_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.MISC_GUI_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.ModifiersContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ModifiersContext__modificationCtx", 
    "_ModifiersContext__modifiers", 
    "modificationCtx", 
    "modifiers"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### helpers.server_settings.ModifiersContext.modificationCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ModifiersContext"
}

### helpers.server_settings.ModifiersContext.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ModifiersContext"
}

### helpers.server_settings.OPTIONAL_DEVICES_USAGE_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.PETS_SYSTEM_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.PLAYER_SUBSCRIPTIONS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.PM_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

### helpers.server_settings.PeripheryRoutingConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._PeripheryRoutingConfig"
  ]
}

### helpers.server_settings.PeripheryRoutingConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PeripheryRoutingConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PeripheryRoutingConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PeripheryRoutingConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PersonalReservesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._PersonalReserves"
  ]
}

### helpers.server_settings.PersonalReservesConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PersonalReservesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PersonalReservesConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PersonalReservesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetBonusConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusById", 
    "getBonusResources", 
    "getBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PetBonusConfig.getBonusById

- Kind: method
- Signature: (self, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetBonusConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/BonusConfig.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetBonusConfig.getBonusResources

- Kind: method
- Signature: (self, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetBonusConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/BonusConfig.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetBonusConfig.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetBonusConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/BonusConfig.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getDefaultNameId", 
    "getIsDefaultNameLocked", 
    "getPet", 
    "getPetBreed", 
    "getPetNames", 
    "getPetNotInShop", 
    "getPetPrice", 
    "getPetSynergyGroupID", 
    "getPetType", 
    "getPetUniqueEvents", 
    "getPetUnlockedBonuses", 
    "getPetUnlockedNamesIDs", 
    "getPets", 
    "getStockNames"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PetConfig.getAvailableBonuses

- Kind: method
- Signature: (self, unlockedPetIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockedPetIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getAvailableNames

- Kind: method
- Signature: (self, unlockedPetIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockedPetIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getDefaultNameId

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getIsDefaultNameLocked

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetBreed

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetNames

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetNotInShop

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetPrice

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetSynergyGroupID

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetType

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetUniqueEvents

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetUnlockedBonuses

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPetUnlockedNamesIDs

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetConfig.getStockNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetConfig.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetEventConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEventById", 
    "getEventRewardID", 
    "getEventType", 
    "getEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PetEventConfig.getEventById

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetEventConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/EventConfig.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetEventConfig.getEventRewardID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetEventConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/EventConfig.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetEventConfig.getEventType

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetEventConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/EventConfig.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetEventConfig.getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetEventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/EventConfig.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetGeneralConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bonusesPerDay", 
    "eventsMaxBattles", 
    "eventsMinBattles", 
    "eventsPerDay", 
    "isEnabled", 
    "showCaseEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PetGeneralConfig.bonusesPerDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PetGeneralConfig"
}

### helpers.server_settings.PetGeneralConfig.eventsMaxBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PetGeneralConfig"
}

### helpers.server_settings.PetGeneralConfig.eventsMinBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PetGeneralConfig"
}

### helpers.server_settings.PetGeneralConfig.eventsPerDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PetGeneralConfig"
}

### helpers.server_settings.PetGeneralConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PetGeneralConfig"
}

### helpers.server_settings.PetGeneralConfig.showCaseEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PetGeneralConfig"
}

### helpers.server_settings.PetPromoConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getAvailablePets", 
    "getPets", 
    "getShopUrl", 
    "getSources", 
    "getUrl", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PetPromoConfig.getAvailablePets

- Kind: method
- Signature: (self, unlockedPetsIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetPromoConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockedPetsIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetPromoConfig.getPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetPromoConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetPromoConfig.getShopUrl

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetPromoConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetPromoConfig.getSources

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetPromoConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetPromoConfig.getUrl

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetPromoConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetPromoConfig.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetPromoConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetPromoConfig.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSynergyConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getSynergeyDecayDays", 
    "getSynergyById", 
    "getSynergyDecayPoints", 
    "getSynergyLevels", 
    "getSynergyPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PetSynergyConfig.getSynergeyDecayDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSynergyConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetSynergyConfig.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSynergyConfig.getSynergyById

- Kind: method
- Signature: (self, synergyId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSynergyConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "synergyId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetSynergyConfig.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSynergyConfig.getSynergyDecayPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSynergyConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetSynergyConfig.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSynergyConfig.getSynergyLevels

- Kind: method
- Signature: (self, synergyId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSynergyConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "synergyId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetSynergyConfig.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSynergyConfig.getSynergyPoints

- Kind: method
- Signature: (self, synergyPointType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSynergyConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "synergyPointType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/PetSynergyConfig.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSystemServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getPetBonusConfig", 
    "getPetEventConfig", 
    "getPetGeneralConfig", 
    "getPetPromoConfig", 
    "getPetSynergyConfig", 
    "getPetsConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PetSystemServerSettings.getPetBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSystemServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSystemServerSettings.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSystemServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSystemServerSettings.getPetGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSystemServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSystemServerSettings.getPetPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSystemServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSystemServerSettings.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSystemServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PetSystemServerSettings.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PetSystemServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PlayLimitsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.PlayLimitsConfig"
  ]
}

### helpers.server_settings.PlayLimitsConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PlayLimitsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PlayLimitsConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PlayLimitsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PlayLimitsConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PlayLimitsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PreModerationConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._PreModerationConfig"
  ]
}

### helpers.server_settings.PreModerationConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PreModerationConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PreModerationConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PreModerationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PremiumConfigs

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

### helpers.server_settings.PrestigeConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GradeKeys", 
    "defaultMaxLevel", 
    "getSortedGrades", 
    "getSortedMainGrades", 
    "getVehiclePoints", 
    "grades", 
    "isEnabled", 
    "prestigeCoefficient", 
    "prestigePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PrestigeConfig.defaultMaxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PrestigeConfig"
}

### helpers.server_settings.PrestigeConfig.getSortedGrades

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PrestigeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "level"
    ], 
    "filename": "scripts/common/prestige_system/prestige_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PrestigeConfig.getSortedMainGrades

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PrestigeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "level"
    ], 
    "filename": "scripts/common/prestige_system/prestige_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PrestigeConfig.getVehiclePoints

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.PrestigeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/prestige_system/prestige_common.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.PrestigeConfig.grades

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PrestigeConfig"
}

### helpers.server_settings.PrestigeConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PrestigeConfig"
}

### helpers.server_settings.PrestigeConfig.prestigeCoefficient

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PrestigeConfig"
}

### helpers.server_settings.PrestigeConfig.prestigePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PrestigeConfig"
}

### helpers.server_settings.PrestigeMilestonesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "milestones"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.PrestigeMilestonesConfig.milestones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.PrestigeMilestonesConfig"
}

### helpers.server_settings.ROLESLOT_FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.RankedBattlesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.RankedBattlesConfig"
  ]
}

### helpers.server_settings.RankedBattlesConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RankedBattlesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RankedBattlesConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RankedBattlesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RankedBattlesConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RankedBattlesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ReferralProgramConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.ReferralProgramConfig"
  ]
}

### helpers.server_settings.ReferralProgramConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ReferralProgramConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ReferralProgramConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ReferralProgramConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ReferralProgramConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ReferralProgramConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.server_settings.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "defaults", 
    "getCurrentCenterID", 
    "getHomeCenterID", 
    "getPlayerHome", 
    "getRoamingServers", 
    "isEnabled", 
    "isInRoaming", 
    "isPlayerInRoaming", 
    "isSameRealm"
  ], 
  "bases": [
    "helpers.server_settings.RoamingSettings"
  ]
}

### helpers.server_settings.RoamingSettings.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings.getCurrentCenterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings.getHomeCenterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings.getPlayerHome

- Kind: method
- Signature: (self, playerDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings.getRoamingServers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings.isInRoaming

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings.isPlayerInRoaming

- Kind: method
- Signature: (self, playerDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.RoamingSettings.isSameRealm

- Kind: method
- Signature: (self, playerDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.RoamingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1490, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### helpers.server_settings.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "extra", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SeniorityAwardsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.SeniorityAwardsConfig"
  ]
}

### helpers.server_settings.SeniorityAwardsConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SeniorityAwardsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SeniorityAwardsConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.SeniorityAwardsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 196, 
  "attribute_names": [
    "_ServerSettings__getGlobalSetting", 
    "_ServerSettings__updateABFeatureTestConfig", 
    "_ServerSettings__updateAdvancedAchievementsConfig", 
    "_ServerSettings__updateBattleMatters", 
    "_ServerSettings__updateBattleRoyale", 
    "_ServerSettings__updateBlueprints", 
    "_ServerSettings__updateBlueprintsConvertSaleConfig", 
    "_ServerSettings__updateClanProfile", 
    "_ServerSettings__updateCollectionsConfig", 
    "_ServerSettings__updateEULA", 
    "_ServerSettings__updateEasyTankEquipConfig", 
    "_ServerSettings__updateEpic", 
    "_ServerSettings__updateEventBattles", 
    "_ServerSettings__updateExchangeRates", 
    "_ServerSettings__updateGiftSystemConfig", 
    "_ServerSettings__updateIngameTournamentConfig", 
    "_ServerSettings__updateLimitedUIConfig", 
    "_ServerSettings__updateLiveOpsWebEventsConfig", 
    "_ServerSettings__updateLootBoxSystemConfig", 
    "_ServerSettings__updateLootBoxesTooltipConfig", 
    "_ServerSettings__updateMapbox", 
    "_ServerSettings__updatePeripheryRoutingConfig", 
    "_ServerSettings__updatePersonalReserves", 
    "_ServerSettings__updatePlayLimitsConfig", 
    "_ServerSettings__updatePreBattleHighlightsConfig", 
    "_ServerSettings__updatePreModerationConfig", 
    "_ServerSettings__updatePrestigeMilestonesConfig", 
    "_ServerSettings__updateProgressiveReward", 
    "_ServerSettings__updateRanked", 
    "_ServerSettings__updateReactiveCommunicationConfig", 
    "_ServerSettings__updateReferralProgramConfig", 
    "_ServerSettings__updateSeniorityAwards", 
    "_ServerSettings__updateShop", 
    "_ServerSettings__updateSquadBonus", 
    "_ServerSettings__updateSteamShadeConfig", 
    "_ServerSettings__updateTournamentsConfig", 
    "_ServerSettings__updateUILogging", 
    "_ServerSettings__updateUnitAssemblerConfig", 
    "_ServerSettings__updateVehiclePostProgressionConfig", 
    "_ServerSettings__updateW2GTConfig", 
    "_ServerSettings__updateWgcg", 
    "_ServerSettings__updateWgnp", 
    "_ServerSettings__updateWinbackConfig", 
    "abFeatureTestConfig", 
    "advancedAchievementsConfig", 
    "battleMattersConfig", 
    "battleRoyale", 
    "blueprintsConfig", 
    "bwHallOfFame", 
    "challengesConfig", 
    "clanProfile", 
    "clear", 
    "collectionsConfig", 
    "eSportCurrentSeason", 
    "elenUpdateInterval", 
    "epicBattles", 
    "epicMetaGame", 
    "eula", 
    "eventBattlesConfig", 
    "exchangeRates", 
    "fileServer", 
    "frontline", 
    "getAchievements20GeneralConfig", 
    "getActiveTestConfirmationConfig", 
    "getAdditionalBonusConfig", 
    "getBattlePassConfig", 
    "getBlueprintsConvertSaleConfig", 
    "getClansConfig", 
    "getConfigModel", 
    "getCrystalRewardConfig", 
    "getCustomizationQuestsConfig", 
    "getDailyQuestConfig", 
    "getDisabledPMOperations", 
    "getDisabledPersonalMissions", 
    "getDogTagsConfig", 
    "getEasyTankEquip", 
    "getHeroVehicles", 
    "getLootBoxConfig", 
    "getLootBoxSystemConfig", 
    "getLootBoxesTooltipConfig", 
    "getMagneticAutoAimConfig", 
    "getMarathonConfig", 
    "getMiscGUISettings", 
    "getOptionalDevicesUsageConfig", 
    "getPetSystemConfig", 
    "getPiggyBankConfig", 
    "getPreferredMapsConfig", 
    "getPremQuestsConfig", 
    "getPremiumCreditsBonus", 
    "getPremiumXPBonus", 
    "getProgressiveRewardConfig", 
    "getRandomBattleLevelsForDemonstrator", 
    "getRandomMapsForDemonstrator", 
    "getReactiveCommunicationConfig", 
    "getSeniorityAwardsConfig", 
    "getSettings", 
    "getSquadRestrictions", 
    "getTradeInConfig", 
    "giftSystemConfig", 
    "ingameTournamentConfig", 
    "isAnonymizerEnabled", 
    "isAutoSellCheckBoxEnabled", 
    "isBattleBoostersEnabled", 
    "isBattleNotifierEnabled", 
    "isBlueprintDataChangedInDiff", 
    "isChatEnabled", 
    "isCollectorVehicleEnabled", 
    "isCommandBattleEnabled", 
    "isCrewBooksPurchaseEnabled", 
    "isCrewBooksSaleEnabled", 
    "isCustomizationEnabled", 
    "isDogTagComponentUnlockingEnabled", 
    "isDogTagCustomizationScreenEnabled", 
    "isDogTagEnabled", 
    "isDogTagInBattleEnabled", 
    "isDogTagInPostBattleEnabled", 
    "isDogTagsBattleMarkerEnabled", 
    "isElenEnabled", 
    "isEpicBattleEnabled", 
    "isEpicRandomAchievementsEnabled", 
    "isEpicRandomEnabled", 
    "isEpicRandomMarkOfMasteryEnabled", 
    "isEpicRandomMarksOnGunEnabled", 
    "isFieldPostEnabled", 
    "isGlobalMapEnabled", 
    "isHangarGeneralChatEnabled", 
    "isHofEnabled", 
    "isJunkCrewConversionEnabled", 
    "isLeaguesEnabled", 
    "isLegacyModeSelectorEnabled", 
    "isLinkWithHoFEnabled", 
    "isLootBoxEnabled", 
    "isLootBoxesEnabled", 
    "isManualEnabled", 
    "isMapsTrainingEnabled", 
    "isMentoringLicenseEnabled", 
    "isNationChangeEnabled", 
    "isOffersEnabled", 
    "isPMBattleProgressEnabled", 
    "isPersonalMissionsEnabled", 
    "isPhysicsSoundEnabled", 
    "isPlayerSubscriptionsEnabled", 
    "isPlayerSubscriptionsEntrypointHidden", 
    "isPreferredMapsEnabled", 
    "isPremiumInPostBattleEnabled", 
    "isPromoLoggingEnabled", 
    "isReferralProgramEnabled", 
    "isSandboxEnabled", 
    "isSessionStatsEnabled", 
    "isShopDataChangedInDiff", 
    "isSkillComponentsEnabled", 
    "isStorageEnabled", 
    "isStrongholdsEnabled", 
    "isTankmanRestoreEnabled", 
    "isTelecomRentalsEnabled", 
    "isTournamentEnabled", 
    "isTrainingBattleEnabled", 
    "isTrophyDevicesEnabled", 
    "isVehicleComparingEnabled", 
    "isVehicleRestoreEnabled", 
    "isWTREnabled", 
    "limitedUIConfig", 
    "liveOpsWebEventsConfig", 
    "lootBoxesTooltipConfig", 
    "mapbox", 
    "pbhConfig", 
    "peripheryRoutingConfig", 
    "personalReservesConfig", 
    "playLimitsConfig", 
    "preModerationConfig", 
    "prestigeConfig", 
    "prestigeMilestonesConfig", 
    "productCatalog", 
    "rankedBattles", 
    "recertificationFormState", 
    "referralProgramConfig", 
    "regionals", 
    "rewardBookId", 
    "roaming", 
    "set", 
    "shop", 
    "spgRedesignFeatures", 
    "squadPremiumBonus", 
    "steamShadeConfig", 
    "stronghold", 
    "telecomConfig", 
    "tournament", 
    "uiLogging", 
    "unitAssemblerConfig", 
    "update", 
    "vehiclePostProgression", 
    "w2gtConfig", 
    "wgcg", 
    "wgnp", 
    "winbackConfig", 
    "xppToConvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.ServerSettings._ServerSettings__getGlobalSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsName", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateABFeatureTestConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateBattleMatters

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateBattleRoyale

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateBlueprints

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateClanProfile

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateCollectionsConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateEULA

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateEasyTankEquipConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateEpic

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateEventBattles

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateExchangeRates

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateGiftSystemConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateIngameTournamentConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateLimitedUIConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateLootBoxSystemConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateMapbox

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updatePeripheryRoutingConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updatePersonalReserves

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updatePlayLimitsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updatePreModerationConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateProgressiveReward

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateRanked

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateReactiveCommunicationConfig

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateReferralProgramConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateSeniorityAwards

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateShop

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateSquadBonus

- Kind: method
- Signature: (self, sourceSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateSteamShadeConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateTournamentsConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateUILogging

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateUnitAssemblerConfig

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateW2GTConfig

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateWgcg

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateWgnp

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings._ServerSettings__updateWinbackConfig

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.abFeatureTestConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.advancedAchievementsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.battleMattersConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.battleRoyale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.blueprintsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.bwHallOfFame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.challengesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.clanProfile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.collectionsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.eSportCurrentSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.elenUpdateInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.epicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.epicMetaGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.eula

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.eventBattlesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.exchangeRates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.fileServer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.frontline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.getAchievements20GeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getActiveTestConfirmationConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getAdditionalBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getBattlePassConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getBlueprintsConvertSaleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getClansConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getConfigModel

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getCrystalRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getCustomizationQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getDailyQuestConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getDisabledPMOperations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getDisabledPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getDogTagsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getEasyTankEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getHeroVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getLootBoxConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getLootBoxSystemConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getLootBoxesTooltipConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getMagneticAutoAimConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getMarathonConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getMiscGUISettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getOptionalDevicesUsageConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getPetSystemConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getPiggyBankConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getPreferredMapsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getPremQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getPremiumCreditsBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getPremiumXPBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getProgressiveRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getRandomBattleLevelsForDemonstrator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getRandomMapsForDemonstrator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getReactiveCommunicationConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getSeniorityAwardsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.getTradeInConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.giftSystemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.ingameTournamentConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.isAnonymizerEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isAutoSellCheckBoxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isBattleBoostersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isBattleNotifierEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isBlueprintDataChangedInDiff

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isCollectorVehicleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isCommandBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isCrewBooksPurchaseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isCrewBooksSaleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isDogTagComponentUnlockingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isDogTagCustomizationScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isDogTagEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isDogTagInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isDogTagInPostBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isDogTagsBattleMarkerEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isElenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isEpicBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isEpicRandomAchievementsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isEpicRandomEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isEpicRandomMarkOfMasteryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isEpicRandomMarksOnGunEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isFieldPostEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isGlobalMapEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isHangarGeneralChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isHofEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isJunkCrewConversionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isLeaguesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isLegacyModeSelectorEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isLinkWithHoFEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isLootBoxEnabled

- Kind: method
- Signature: (self, boxId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isLootBoxesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isManualEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isMapsTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isMentoringLicenseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isNationChangeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isOffersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isPMBattleProgressEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isPersonalMissionsEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isPhysicsSoundEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isPlayerSubscriptionsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isPlayerSubscriptionsEntrypointHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isPreferredMapsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isPremiumInPostBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isPromoLoggingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isReferralProgramEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isSandboxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isSessionStatsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isShopDataChangedInDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "fieldName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isSkillComponentsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isStorageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isStrongholdsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isTankmanRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isTournamentEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isTrainingBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isTrophyDevicesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isVehicleComparingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isVehicleRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.isWTREnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.limitedUIConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.liveOpsWebEventsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.mapbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.pbhConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.peripheryRoutingConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.personalReservesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.playLimitsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.preModerationConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.prestigeConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.prestigeMilestonesConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.productCatalog

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.rankedBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.recertificationFormState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.referralProgramConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.regionals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.rewardBookId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.roaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.set

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.shop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.spgRedesignFeatures

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.squadPremiumBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.steamShadeConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.stronghold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.telecomConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.tournament

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.uiLogging

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.unitAssemblerConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.ServerSettings.vehiclePostProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.w2gtConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.wgcg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.wgnp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.xppToConvert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.ServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 2925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.SoftException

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

### helpers.server_settings.SwitchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings.TELECOM_RENTALS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.TOURNAMENT_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.TRADE_IN_CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.server_settings.VehiclePostProgressionConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults", 
    "isEnabled", 
    "isRoleSlotEnabled", 
    "isSetupSwitchEnabled", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._VehiclePostProgression"
  ]
}

### helpers.server_settings.VehiclePostProgressionConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.VehiclePostProgressionConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.VehiclePostProgressionConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.VehiclePostProgressionConfig"
}

### helpers.server_settings.VehiclePostProgressionConfig.isRoleSlotEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.VehiclePostProgressionConfig"
}

### helpers.server_settings.VehiclePostProgressionConfig.isSetupSwitchEnabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.VehiclePostProgressionConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.VehiclePostProgressionConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.VehiclePostProgressionConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.WinbackConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.WinbackConfig"
  ]
}

### helpers.server_settings.WinbackConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.WinbackConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.WinbackConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.WinbackConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.WinbackConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings.WinbackConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ABFeatureTestConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._ABFeatureTestConfig"
  ]
}

### helpers.server_settings._ABFeatureTestConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ABFeatureTestConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ABFeatureTestConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ABFeatureTestConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ABFeatureTestConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ABFeatureTestConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._AdvancedAchievementsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._AdvancedAchievementsConfig"
  ]
}

### helpers.server_settings._AdvancedAchievementsConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._AdvancedAchievementsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._AdvancedAchievementsConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._AdvancedAchievementsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._AdvancedAchievementsConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._AdvancedAchievementsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BattleMattersConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._BattleMattersConfig"
  ]
}

### helpers.server_settings._BattleMattersConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BattleMattersConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BattleMattersConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BattleMattersConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BattleMattersConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BattleMattersConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "allowConversion", 
    "countAndDiscountByLevels", 
    "defaults", 
    "enabled", 
    "getAllianceConversionCoeffs", 
    "getFragmentCount", 
    "getFragmentDiscount", 
    "getRequiredFragmentsForConversion", 
    "isBlueprintModeChange", 
    "isBlueprintsAvailable", 
    "useBlueprints"
  ], 
  "bases": [
    "helpers.server_settings._BlueprintsConfig"
  ]
}

### helpers.server_settings._BlueprintsConfig.allowConversion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.countAndDiscountByLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.enabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.getAllianceConversionCoeffs

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.getFragmentCount

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.getFragmentDiscount

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.getRequiredFragmentsForConversion

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.isBlueprintModeChange

- Kind: method
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.isBlueprintsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConfig.useBlueprints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConvertSaleConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "asDict", 
    "getOptions", 
    "isEnabled", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._BlueprintsConvertSaleConfig"
  ]
}

### helpers.server_settings._BlueprintsConvertSaleConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConvertSaleConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConvertSaleConfig.getOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConvertSaleConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConvertSaleConfig.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConvertSaleConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BlueprintsConvertSaleConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BlueprintsConvertSaleConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BwHallOfFame

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings._BwHallOfFame"
  ]
}

### helpers.server_settings._BwHallOfFame.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BwHallOfFame", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BwProductCatalog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings._BwProductCatalog"
  ]
}

### helpers.server_settings._BwProductCatalog.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BwProductCatalog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._BwShop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._BwShop"
  ]
}

### helpers.server_settings._BwShop.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._BwShop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ClanProfile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaults", 
    "isEnabled"
  ], 
  "bases": [
    "helpers.server_settings._ClanProfile"
  ]
}

### helpers.server_settings._ClanProfile.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ClanProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ClanProfile.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ClanProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ESportCurrentSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults", 
    "getFinishTime", 
    "getID", 
    "getStartTime"
  ], 
  "bases": [
    "helpers.server_settings._ESportSeason"
  ]
}

### helpers.server_settings._ESportCurrentSeason.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ESportCurrentSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ESportCurrentSeason.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ESportCurrentSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ESportCurrentSeason.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ESportCurrentSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ESportCurrentSeason.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ESportCurrentSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EULA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults", 
    "isDemoAccEnabled", 
    "isEnabled", 
    "isSteamAccEnabled"
  ], 
  "bases": [
    "helpers.server_settings._EULA"
  ]
}

### helpers.server_settings._EULA.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EULA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EULA.isDemoAccEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EULA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EULA.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EULA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EULA.isSteamAccEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EULA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EpicMetaGameConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._EpicMetaGameConfig"
  ]
}

### helpers.server_settings._EpicMetaGameConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EpicMetaGameConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EpicMetaGameConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EpicMetaGameConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EventBattlesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._EventBattlesConfig"
  ]
}

### helpers.server_settings._EventBattlesConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EventBattlesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EventBattlesConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EventBattlesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._EventBattlesConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._EventBattlesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ExchangeRatesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._ExchangeRatesConfig"
  ]
}

### helpers.server_settings._ExchangeRatesConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ExchangeRatesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ExchangeRatesConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ExchangeRatesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileServerSettings__getUrl", 
    "defaults", 
    "getClanEmblem64x64VehicleUrl", 
    "getClanEmblemBySize", 
    "getCollectionsContentConfigUrl", 
    "getGameLoadingConfigUrl", 
    "getMissionsDecorationUrl", 
    "getMissionsTokenDescrsUrl", 
    "getMissionsTokenImageUrl", 
    "getOffersRootUrl", 
    "getRareAchievement128x128Url", 
    "getRareAchievement67x71Url", 
    "getRareAchievementTextsUrl", 
    "getServiceRecordCustomizationRootUrl", 
    "getUrls"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings._FileServerSettings._FileServerSettings__getUrl

- Kind: method
- Signature: (self, urlKey, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "urlKey"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getClanEmblem64x64VehicleUrl

- Kind: method
- Signature: (self, clanDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getClanEmblemBySize

- Kind: method
- Signature: (self, clanDBID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDBID", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getCollectionsContentConfigUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getGameLoadingConfigUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getMissionsDecorationUrl

- Kind: method
- Signature: (self, decorationID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "decorationID", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getMissionsTokenDescrsUrl

- Kind: method
- Signature: (self, langID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "langID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getMissionsTokenImageUrl

- Kind: method
- Signature: (self, tokenID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getOffersRootUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getRareAchievement128x128Url

- Kind: method
- Signature: (self, rareAchieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rareAchieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getRareAchievement67x71Url

- Kind: method
- Signature: (self, rareAchieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rareAchieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getRareAchievementTextsUrl

- Kind: method
- Signature: (self, langID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "langID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getServiceRecordCustomizationRootUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FileServerSettings.getUrls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FileServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._FrontlineSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings._FrontlineSettings"
  ]
}

### helpers.server_settings._FrontlineSettings.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._FrontlineSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._IngameTournamentConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_preprocessData", 
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

### helpers.server_settings._IngameTournamentConfig._preprocessData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._IngameTournamentConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._IngameTournamentConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._IngameTournamentConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._IngameTournamentConfigByTournamentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_preprocessData", 
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

### helpers.server_settings._IngameTournamentConfigByTournamentType._preprocessData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._IngameTournamentConfigByTournamentType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._IngameTournamentConfigByTournamentType.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._IngameTournamentConfigByTournamentType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._IngameTournamentShopConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_preprocessData", 
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

### helpers.server_settings._IngameTournamentShopConfig._preprocessData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._IngameTournamentShopConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._IngameTournamentShopConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._IngameTournamentShopConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._IngameTournamentShowmatchConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

### helpers.server_settings._IngameTournamentShowmatchConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._IngameTournamentShowmatchConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._LimitedUIConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "hasRules", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._LimitedUIConfig"
  ]
}

### helpers.server_settings._LimitedUIConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._LimitedUIConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._LimitedUIConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._LimitedUIConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._LimitedUIConfig.hasRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._LimitedUIConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._LimitedUIConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._LimitedUIConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._LootBoxSystemConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_LootBoxSystemConfig__packEventConfigs", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._LootBoxSystemConfig"
  ]
}

### helpers.server_settings._LootBoxSystemConfig._LootBoxSystemConfig__packEventConfigs

- Kind: method
- Signature: (cls, dataToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._LootBoxSystemConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dataToUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._LootBoxSystemConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._LootBoxSystemConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._MapboxConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._MapboxConfig"
  ]
}

### helpers.server_settings._MapboxConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._MapboxConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._MapboxConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._MapboxConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._MapboxConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._MapboxConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._PreBattleHighlightsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.PreBattleHighlightsConfig"
  ]
}

### helpers.server_settings._PreBattleHighlightsConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._PreBattleHighlightsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._PreBattleHighlightsConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._PreBattleHighlightsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ProgressiveReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._ProgressiveReward"
  ]
}

### helpers.server_settings._ProgressiveReward.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ProgressiveReward", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ReactiveCommunicationConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "asDict"
  ], 
  "bases": [
    "helpers.server_settings._ReactiveCommunicationConfig"
  ]
}

### helpers.server_settings._ReactiveCommunicationConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ReactiveCommunicationConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._RegionalSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults", 
    "getDayStartingTime", 
    "getGameDayStartingTime", 
    "getWeekStartingDay"
  ], 
  "bases": [
    "helpers.server_settings._RegionalSettings"
  ]
}

### helpers.server_settings._RegionalSettings.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._RegionalSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._RegionalSettings.getDayStartingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._RegionalSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._RegionalSettings.getGameDayStartingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._RegionalSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._RegionalSettings.getWeekStartingDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._RegionalSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._ServerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "centerID", 
    "dbidMax", 
    "dbidMin", 
    "isPlayerHome", 
    "regionCode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings._ServerInfo.isPlayerHome

- Kind: method
- Signature: (self, playerDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._ServerInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SpgRedesignFeatures

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaults", 
    "isStunEnabled"
  ], 
  "bases": [
    "helpers.server_settings._SpgRedesignFeatures"
  ]
}

### helpers.server_settings._SpgRedesignFeatures.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SpgRedesignFeatures", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SpgRedesignFeatures.isStunEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SpgRedesignFeatures", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SquadPremiumBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SquadPremiumBonus__extractFields", 
    "create", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._SquadPremiumBonus"
  ]
}

### helpers.server_settings._SquadPremiumBonus._SquadPremiumBonus__extractFields

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SquadPremiumBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SquadPremiumBonus.create

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SquadPremiumBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SquadPremiumBonus.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SquadPremiumBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SquadPremiumBonus.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SquadPremiumBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SteamShadeConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._SteamShadeConfig"
  ]
}

### helpers.server_settings._SteamShadeConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SteamShadeConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SteamShadeConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SteamShadeConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._SteamShadeConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._SteamShadeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._StrongholdSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings._StrongholdSettings"
  ]
}

### helpers.server_settings._StrongholdSettings.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._StrongholdSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._TelecomConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TelecomConfig__bundleIdToProvider", 
    "defaults", 
    "getInternetProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.server_settings._TelecomConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._TelecomConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._TelecomConfig.getInternetProvider

- Kind: method
- Signature: (self, bundleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._TelecomConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._TournamentSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._TournamentSettings"
  ]
}

### helpers.server_settings._TournamentSettings.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._TournamentSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._TournamentSettings.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._TournamentSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UILogging

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaults", 
    "isEnabled"
  ], 
  "bases": [
    "helpers.server_settings._UILogging"
  ]
}

### helpers.server_settings._UILogging.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UILogging", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UILogging.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UILogging", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "getAllowedTankLevels", 
    "getConfigOfQueue", 
    "getExtendTierFilter", 
    "isAssemblingEnabled", 
    "isPrebattleSupported", 
    "isTankLevelPreferenceEnabled", 
    "isVoicePreferenceEnabled", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._UnitAssemblerConfig"
  ]
}

### helpers.server_settings._UnitAssemblerConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.getConfigOfQueue

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.getExtendTierFilter

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.isAssemblingEnabled

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.isPrebattleSupported

- Kind: method
- Signature: (prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.isVoicePreferenceEnabled

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._UnitAssemblerConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._UnitAssemblerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._W2GTConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "getTimeLimitByStage", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._W2GTConfig"
  ]
}

### helpers.server_settings._W2GTConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._W2GTConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._W2GTConfig.getTimeLimitByStage

- Kind: method
- Signature: (self, stage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._W2GTConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._W2GTConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._W2GTConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgcg

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "defaults", 
    "getAccessorType", 
    "getGateUrl", 
    "getLoginOnStart", 
    "isEnabled", 
    "isJwtEnabled"
  ], 
  "bases": [
    "helpers.server_settings._Wgcg"
  ]
}

### helpers.server_settings._Wgcg.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgcg", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgcg.getAccessorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgcg", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgcg.getGateUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgcg", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgcg.getLoginOnStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgcg", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgcg.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgcg", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgcg.isJwtEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgcg", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgnp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults", 
    "getUrl", 
    "isEnabled", 
    "isRenameApiEnabled"
  ], 
  "bases": [
    "helpers.server_settings._Wgnp"
  ]
}

### helpers.server_settings._Wgnp.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgnp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgnp.getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgnp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgnp.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgnp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._Wgnp.isRenameApiEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._Wgnp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._crystalRewardConfigSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "helpers.server_settings._crystalRewardConfigSection"
  ]
}

### helpers.server_settings._crystalRewardInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_crystalRewardInfo(level, arenaType, winTop3, loseTop3, winTop10, loseTop10, topLength, firstTopLength, vehTypeCompDescr)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arenaType", 
    "firstTopLength", 
    "level", 
    "loseTop10", 
    "loseTop3", 
    "topLength", 
    "vehTypeCompDescr", 
    "winTop10", 
    "winTop3"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.server_settings._crystalRewardInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._crystalRewardInfo", 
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

### helpers.server_settings._crystalRewardInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _crystalRewardInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.server_settings._crystalRewardInfo", 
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

### helpers.server_settings._crystalRewardInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _crystalRewardInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.server_settings._crystalRewardInfo", 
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

### helpers.server_settings._crystalRewardInfo.arenaType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardInfo.firstTopLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardInfo.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardInfo.loseTop10

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardInfo.loseTop3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardInfo.topLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardInfo.vehTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardInfo.winTop10

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardInfo.winTop3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings._crystalRewardInfo"
}

### helpers.server_settings._crystalRewardsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIG_NAME", 
    "_crystalRewardsConfig__isCrystalEarnPossible", 
    "_crystalRewardsConfig__makeRewardInfo", 
    "getLevelsRewardInfoData", 
    "getVehiclesRewardInfoData", 
    "isCrystalEarnPossible"
  ], 
  "bases": [
    "helpers.server_settings._crystalRewardsConfig"
  ]
}

### helpers.server_settings._crystalRewardsConfig._crystalRewardsConfig__isCrystalEarnPossible

- Kind: method
- Signature: (self, arenaType, rewardData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._crystalRewardsConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaType", 
      "rewardData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._crystalRewardsConfig._crystalRewardsConfig__makeRewardInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._crystalRewardsConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "level", 
      "arenaBonusType", 
      "scoreData", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._crystalRewardsConfig.getLevelsRewardInfoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._crystalRewardsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._crystalRewardsConfig.getVehiclesRewardInfoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._crystalRewardsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._crystalRewardsConfig.isCrystalEarnPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.server_settings._crystalRewardsConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaType", 
      "battleModifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### helpers.server_settings.chain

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

### helpers.server_settings.getSchemaManager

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
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.namedtuple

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

### helpers.server_settings.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.server_settings.settingsBlock

- Kind: function
- Signature: (className, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "className", 
      "fields"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### helpers.server_settings.updateDict

- Kind: function
- Signature: (sourceDict, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sourceDict", 
      "diffDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.server_settings.viewitems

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

### helpers.server_settings.viewvalues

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

- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig._getAutoGeneratingRules (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig._getLayout (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.getAutoGeneratingExtraRules (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.getAutoGeneratingMainRules (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.getLayoutLength (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.getManualRules (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.getRequiredCountOfBattles (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.getStagesOfWTR (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.isLayoutEnabled (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.isLogSettingLayoutEnabled (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.isSummaryEnabled (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — DECLARES_METHOD → helpers.server_settings.Achievements20GeneralConfig.isWTREnabled (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.BONUS_CAPS — DECLARES_METHOD → helpers.server_settings.BONUS_CAPS.check (Runtime class dictionary)
- helpers.server_settings.BONUS_CAPS — DECLARES_METHOD → helpers.server_settings.BONUS_CAPS.checkAll (Runtime class dictionary)
- helpers.server_settings.BONUS_CAPS — DECLARES_METHOD → helpers.server_settings.BONUS_CAPS.checkAny (Runtime class dictionary)
- helpers.server_settings.BONUS_CAPS — DECLARES_METHOD → helpers.server_settings.BONUS_CAPS.get (Runtime class dictionary)
- helpers.server_settings.BONUS_CAPS — DECLARES_METHOD → helpers.server_settings.BONUS_CAPS.init (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers._initFromConfig (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers._initFromDescr (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.descr (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.domain (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.get (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.getConstantsModification (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.getVehicleModification (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.haveDomain (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.haveScope (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.id (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.retrieveDescr (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — DECLARES_METHOD → helpers.server_settings.BattleModifiers.scope (Runtime class dictionary)
- helpers.server_settings.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- helpers.server_settings.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- helpers.server_settings.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.bonusPointsList (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.capBonus (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.capBonusForVehTypeCompDescr (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.capBonusList (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getAllRegularChaptersStarterPack (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getAvailableStyles (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getBattlePassCost (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getChapter (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getChapterBorders (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getChapterExpireTimestamp (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getChapterIDs (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getChapterLevels (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getChapterRewards (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getChapterStarterPack (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getChapterStyleID (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getExtraChapterIds (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getFreeReward (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getMainChapterIds (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getMaxChapterLevel (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getMaxChapterPoints (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getPaidReward (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getRegularChapterIds (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getRewardByMask (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getRewardByType (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getRewardTypes (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getSeasonRewards (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getSpecialVehicles (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getSpecialVehiclesByGameMode (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getTags (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.getTankmenScreens (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isActive (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isBuyingAllowed (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isDisabled (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isEnabled (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isExtraChapter (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isGameModeEnabled (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isPaused (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isRegularChapter (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isSeasonTimeOver (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.isSpecialVehicle (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.iterRewardRanges (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.vehicleCapacity (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_METHOD → helpers.server_settings.BattlePassConfig.vehicleContribution (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.chapters (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.currentCollectionId (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.finalOfferTime (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.isHoliday (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.isPostProgressionPresent (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.mode (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.points (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.postProgressionChapterID (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.postProgressionCycleLength (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.seasonFinish (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.seasonID (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.seasonNum (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.seasonStart (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.vehCDCaps (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — DECLARES_PROPERTY → helpers.server_settings.BattlePassConfig.vehLevelCaps (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.BattleRoyaleConfig — DECLARES_METHOD → helpers.server_settings.BattleRoyaleConfig._BattleRoyaleConfig__packStpCoinAwardConfig (Runtime class dictionary)
- helpers.server_settings.BattleRoyaleConfig — DECLARES_METHOD → helpers.server_settings.BattleRoyaleConfig.asDict (Runtime class dictionary)
- helpers.server_settings.BattleRoyaleConfig — DECLARES_METHOD → helpers.server_settings.BattleRoyaleConfig.defaults (Runtime class dictionary)
- helpers.server_settings.BattleRoyaleConfig — DECLARES_METHOD → helpers.server_settings.BattleRoyaleConfig.replace (Runtime class dictionary)
- helpers.server_settings.BattleRoyaleConfig — INHERITS → helpers.server_settings.BattleRoyaleConfig (Runtime class __bases__)
- helpers.server_settings.BonusCapsConst — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.ChallengesConfig — DECLARES_METHOD → helpers.server_settings.ChallengesConfig.getChallengeConfig (Runtime class dictionary)
- helpers.server_settings.ChallengesConfig — DECLARES_PROPERTY → helpers.server_settings.ChallengesConfig.challengesConfigs (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig — DECLARES_PROPERTY → helpers.server_settings.ChallengesConfig.challengesIDs (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig — DECLARES_PROPERTY → helpers.server_settings.ChallengesConfig.enabledChallengesIDs (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig — DECLARES_PROPERTY → helpers.server_settings.ChallengesConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig — DECLARES_PROPERTY → helpers.server_settings.ChallengesConfig.specialChallengesIDs (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.ClansConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.ClientReqStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.CollectionsConfig — DECLARES_METHOD → helpers.server_settings.CollectionsConfig._CollectionsConfig__packCollectionConfigs (Runtime class dictionary)
- helpers.server_settings.CollectionsConfig — DECLARES_METHOD → helpers.server_settings.CollectionsConfig.getCollection (Runtime class dictionary)
- helpers.server_settings.CollectionsConfig — DECLARES_METHOD → helpers.server_settings.CollectionsConfig.getRawData (Runtime class dictionary)
- helpers.server_settings.CollectionsConfig — DECLARES_METHOD → helpers.server_settings.CollectionsConfig.replace (Runtime class dictionary)
- helpers.server_settings.CollectionsConfig — INHERITS → collections_common.CollectionsConfig (Runtime class __bases__)
- helpers.server_settings.CollectorVehicleConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- helpers.server_settings.EasyTankEquipConfig — DECLARES_METHOD → helpers.server_settings.EasyTankEquipConfig.asDict (Runtime class dictionary)
- helpers.server_settings.EasyTankEquipConfig — DECLARES_METHOD → helpers.server_settings.EasyTankEquipConfig.replace (Runtime class dictionary)
- helpers.server_settings.EasyTankEquipConfig — INHERITS → helpers.server_settings.EasyTankEquipConfig (Runtime class __bases__)
- helpers.server_settings.EpicGameConfig — DECLARES_METHOD → helpers.server_settings.EpicGameConfig.asDict (Runtime class dictionary)
- helpers.server_settings.EpicGameConfig — DECLARES_METHOD → helpers.server_settings.EpicGameConfig.defaults (Runtime class dictionary)
- helpers.server_settings.EpicGameConfig — DECLARES_METHOD → helpers.server_settings.EpicGameConfig.replace (Runtime class dictionary)
- helpers.server_settings.EpicGameConfig — INHERITS → helpers.server_settings.EpicGameConfig (Runtime class __bases__)
- helpers.server_settings.Event — DECLARES_METHOD → helpers.server_settings.Event.clear (Runtime class dictionary)
- helpers.server_settings.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- helpers.server_settings.GiftEventConfig — DECLARES_METHOD → helpers.server_settings.GiftEventConfig.defaults (Runtime class dictionary)
- helpers.server_settings.GiftEventConfig — DECLARES_PROPERTY → helpers.server_settings.GiftEventConfig.isDisabled (Runtime property descriptor)
- helpers.server_settings.GiftEventConfig — DECLARES_PROPERTY → helpers.server_settings.GiftEventConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.GiftEventConfig — DECLARES_PROPERTY → helpers.server_settings.GiftEventConfig.isSuspended (Runtime property descriptor)
- helpers.server_settings.GiftEventConfig — INHERITS → helpers.server_settings._GiftEventConfig (Runtime class __bases__)
- helpers.server_settings.GiftEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.GiftEventState — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.GiftSystemConfig — DECLARES_METHOD → helpers.server_settings.GiftSystemConfig._GiftSystemConfig__getItemToEventMap (Runtime class dictionary)
- helpers.server_settings.GiftSystemConfig — DECLARES_METHOD → helpers.server_settings.GiftSystemConfig._GiftSystemConfig__packEventConfigs (Runtime class dictionary)
- helpers.server_settings.GiftSystemConfig — DECLARES_METHOD → helpers.server_settings.GiftSystemConfig.defaults (Runtime class dictionary)
- helpers.server_settings.GiftSystemConfig — DECLARES_METHOD → helpers.server_settings.GiftSystemConfig.replace (Runtime class dictionary)
- helpers.server_settings.GiftSystemConfig — INHERITS → helpers.server_settings._GiftSystemConfig (Runtime class __bases__)
- helpers.server_settings.IngameTournamentType — INHERITS → enum.Enum (Runtime class __bases__)
- helpers.server_settings.LiveOpsWebEventsConfig — DECLARES_METHOD → helpers.server_settings.LiveOpsWebEventsConfig.asDict (Runtime class dictionary)
- helpers.server_settings.LiveOpsWebEventsConfig — DECLARES_METHOD → helpers.server_settings.LiveOpsWebEventsConfig.defaults (Runtime class dictionary)
- helpers.server_settings.LiveOpsWebEventsConfig — DECLARES_METHOD → helpers.server_settings.LiveOpsWebEventsConfig.replace (Runtime class dictionary)
- helpers.server_settings.LiveOpsWebEventsConfig — INHERITS → helpers.server_settings.LiveOpsWebEventsConfig (Runtime class __bases__)
- helpers.server_settings.LootBoxSystemEventConfig — DECLARES_METHOD → helpers.server_settings.LootBoxSystemEventConfig.getActiveTime (Runtime class dictionary)
- helpers.server_settings.LootBoxSystemEventConfig — INHERITS → helpers.server_settings._LootBoxSystemEventConfig (Runtime class __bases__)
- helpers.server_settings.LootBoxesTooltipConfig — DECLARES_METHOD → helpers.server_settings.LootBoxesTooltipConfig.asDict (Runtime class dictionary)
- helpers.server_settings.LootBoxesTooltipConfig — DECLARES_METHOD → helpers.server_settings.LootBoxesTooltipConfig.replace (Runtime class dictionary)
- helpers.server_settings.LootBoxesTooltipConfig — INHERITS → helpers.server_settings.LootBoxesTooltipConfig (Runtime class __bases__)
- helpers.server_settings.LuiRuleTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- helpers.server_settings.ModifiersContext — DECLARES_PROPERTY → helpers.server_settings.ModifiersContext.modificationCtx (Runtime property descriptor)
- helpers.server_settings.ModifiersContext — DECLARES_PROPERTY → helpers.server_settings.ModifiersContext.modifiers (Runtime property descriptor)
- helpers.server_settings.ModifiersContext — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- helpers.server_settings.PM_SWITCHES — INHERITS → potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- helpers.server_settings.PeripheryRoutingConfig — DECLARES_METHOD → helpers.server_settings.PeripheryRoutingConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PeripheryRoutingConfig — DECLARES_METHOD → helpers.server_settings.PeripheryRoutingConfig.replace (Runtime class dictionary)
- helpers.server_settings.PeripheryRoutingConfig — INHERITS → helpers.server_settings._PeripheryRoutingConfig (Runtime class __bases__)
- helpers.server_settings.PersonalReservesConfig — DECLARES_METHOD → helpers.server_settings.PersonalReservesConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PersonalReservesConfig — DECLARES_METHOD → helpers.server_settings.PersonalReservesConfig.replace (Runtime class dictionary)
- helpers.server_settings.PersonalReservesConfig — INHERITS → helpers.server_settings._PersonalReserves (Runtime class __bases__)
- helpers.server_settings.PetBonusConfig — DECLARES_METHOD → helpers.server_settings.PetBonusConfig.getBonusById (Runtime class dictionary)
- helpers.server_settings.PetBonusConfig — DECLARES_METHOD → helpers.server_settings.PetBonusConfig.getBonusResources (Runtime class dictionary)
- helpers.server_settings.PetBonusConfig — DECLARES_METHOD → helpers.server_settings.PetBonusConfig.getBonuses (Runtime class dictionary)
- helpers.server_settings.PetBonusConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getAvailableBonuses (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getAvailableNames (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getDefaultNameId (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getIsDefaultNameLocked (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPet (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetBreed (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetNames (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetNotInShop (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetPrice (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetSynergyGroupID (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetType (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetUniqueEvents (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetUnlockedBonuses (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPetUnlockedNamesIDs (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getPets (Runtime class dictionary)
- helpers.server_settings.PetConfig — DECLARES_METHOD → helpers.server_settings.PetConfig.getStockNames (Runtime class dictionary)
- helpers.server_settings.PetConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetEventConfig — DECLARES_METHOD → helpers.server_settings.PetEventConfig.getEventById (Runtime class dictionary)
- helpers.server_settings.PetEventConfig — DECLARES_METHOD → helpers.server_settings.PetEventConfig.getEventRewardID (Runtime class dictionary)
- helpers.server_settings.PetEventConfig — DECLARES_METHOD → helpers.server_settings.PetEventConfig.getEventType (Runtime class dictionary)
- helpers.server_settings.PetEventConfig — DECLARES_METHOD → helpers.server_settings.PetEventConfig.getEvents (Runtime class dictionary)
- helpers.server_settings.PetEventConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetGeneralConfig — DECLARES_PROPERTY → helpers.server_settings.PetGeneralConfig.bonusesPerDay (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig — DECLARES_PROPERTY → helpers.server_settings.PetGeneralConfig.eventsMaxBattles (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig — DECLARES_PROPERTY → helpers.server_settings.PetGeneralConfig.eventsMinBattles (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig — DECLARES_PROPERTY → helpers.server_settings.PetGeneralConfig.eventsPerDay (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig — DECLARES_PROPERTY → helpers.server_settings.PetGeneralConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig — DECLARES_PROPERTY → helpers.server_settings.PetGeneralConfig.showCaseEnabled (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetPromoConfig — DECLARES_METHOD → helpers.server_settings.PetPromoConfig.getAvailablePets (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig — DECLARES_METHOD → helpers.server_settings.PetPromoConfig.getPets (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig — DECLARES_METHOD → helpers.server_settings.PetPromoConfig.getShopUrl (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig — DECLARES_METHOD → helpers.server_settings.PetPromoConfig.getSources (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig — DECLARES_METHOD → helpers.server_settings.PetPromoConfig.getUrl (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig — DECLARES_METHOD → helpers.server_settings.PetPromoConfig.isEnabled (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetSynergyConfig — DECLARES_METHOD → helpers.server_settings.PetSynergyConfig.getSynergeyDecayDays (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig — DECLARES_METHOD → helpers.server_settings.PetSynergyConfig.getSynergyById (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig — DECLARES_METHOD → helpers.server_settings.PetSynergyConfig.getSynergyDecayPoints (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig — DECLARES_METHOD → helpers.server_settings.PetSynergyConfig.getSynergyLevels (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig — DECLARES_METHOD → helpers.server_settings.PetSynergyConfig.getSynergyPoints (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetSystemServerSettings — DECLARES_METHOD → helpers.server_settings.PetSystemServerSettings.getPetBonusConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings — DECLARES_METHOD → helpers.server_settings.PetSystemServerSettings.getPetEventConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings — DECLARES_METHOD → helpers.server_settings.PetSystemServerSettings.getPetGeneralConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings — DECLARES_METHOD → helpers.server_settings.PetSystemServerSettings.getPetPromoConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings — DECLARES_METHOD → helpers.server_settings.PetSystemServerSettings.getPetSynergyConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings — DECLARES_METHOD → helpers.server_settings.PetSystemServerSettings.getPetsConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PlayLimitsConfig — DECLARES_METHOD → helpers.server_settings.PlayLimitsConfig.asDict (Runtime class dictionary)
- helpers.server_settings.PlayLimitsConfig — DECLARES_METHOD → helpers.server_settings.PlayLimitsConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PlayLimitsConfig — DECLARES_METHOD → helpers.server_settings.PlayLimitsConfig.replace (Runtime class dictionary)
- helpers.server_settings.PlayLimitsConfig — INHERITS → helpers.server_settings.PlayLimitsConfig (Runtime class __bases__)
- helpers.server_settings.PreModerationConfig — DECLARES_METHOD → helpers.server_settings.PreModerationConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PreModerationConfig — DECLARES_METHOD → helpers.server_settings.PreModerationConfig.replace (Runtime class dictionary)
- helpers.server_settings.PreModerationConfig — INHERITS → helpers.server_settings._PreModerationConfig (Runtime class __bases__)
- helpers.server_settings.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PrestigeConfig — DECLARES_METHOD → helpers.server_settings.PrestigeConfig.getSortedGrades (Runtime class dictionary)
- helpers.server_settings.PrestigeConfig — DECLARES_METHOD → helpers.server_settings.PrestigeConfig.getSortedMainGrades (Runtime class dictionary)
- helpers.server_settings.PrestigeConfig — DECLARES_METHOD → helpers.server_settings.PrestigeConfig.getVehiclePoints (Runtime class dictionary)
- helpers.server_settings.PrestigeConfig — DECLARES_PROPERTY → helpers.server_settings.PrestigeConfig.defaultMaxLevel (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig — DECLARES_PROPERTY → helpers.server_settings.PrestigeConfig.grades (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig — DECLARES_PROPERTY → helpers.server_settings.PrestigeConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig — DECLARES_PROPERTY → helpers.server_settings.PrestigeConfig.prestigeCoefficient (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig — DECLARES_PROPERTY → helpers.server_settings.PrestigeConfig.prestigePoints (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PrestigeMilestonesConfig — DECLARES_PROPERTY → helpers.server_settings.PrestigeMilestonesConfig.milestones (Runtime property descriptor)
- helpers.server_settings.PrestigeMilestonesConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.RankedBattlesConfig — DECLARES_METHOD → helpers.server_settings.RankedBattlesConfig.asDict (Runtime class dictionary)
- helpers.server_settings.RankedBattlesConfig — DECLARES_METHOD → helpers.server_settings.RankedBattlesConfig.defaults (Runtime class dictionary)
- helpers.server_settings.RankedBattlesConfig — DECLARES_METHOD → helpers.server_settings.RankedBattlesConfig.replace (Runtime class dictionary)
- helpers.server_settings.RankedBattlesConfig — INHERITS → helpers.server_settings.RankedBattlesConfig (Runtime class __bases__)
- helpers.server_settings.ReferralProgramConfig — DECLARES_METHOD → helpers.server_settings.ReferralProgramConfig.asDict (Runtime class dictionary)
- helpers.server_settings.ReferralProgramConfig — DECLARES_METHOD → helpers.server_settings.ReferralProgramConfig.defaults (Runtime class dictionary)
- helpers.server_settings.ReferralProgramConfig — DECLARES_METHOD → helpers.server_settings.ReferralProgramConfig.replace (Runtime class dictionary)
- helpers.server_settings.ReferralProgramConfig — INHERITS → helpers.server_settings.ReferralProgramConfig (Runtime class __bases__)
- helpers.server_settings.ReprInjector — DECLARES_METHOD → helpers.server_settings.ReprInjector.simple (Runtime class dictionary)
- helpers.server_settings.ReprInjector — DECLARES_METHOD → helpers.server_settings.ReprInjector.withParent (Runtime class dictionary)
- helpers.server_settings.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.defaults (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.getCurrentCenterID (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.getHomeCenterID (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.getPlayerHome (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.getRoamingServers (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.isEnabled (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.isInRoaming (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.isPlayerInRoaming (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — DECLARES_METHOD → helpers.server_settings.RoamingSettings.isSameRealm (Runtime class dictionary)
- helpers.server_settings.RoamingSettings — INHERITS → helpers.server_settings.RoamingSettings (Runtime class __bases__)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.all (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — DECLARES_METHOD → helpers.server_settings.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.SeniorityAwardsConfig — DECLARES_METHOD → helpers.server_settings.SeniorityAwardsConfig.asDict (Runtime class dictionary)
- helpers.server_settings.SeniorityAwardsConfig — DECLARES_METHOD → helpers.server_settings.SeniorityAwardsConfig.replace (Runtime class dictionary)
- helpers.server_settings.SeniorityAwardsConfig — INHERITS → helpers.server_settings.SeniorityAwardsConfig (Runtime class __bases__)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__getGlobalSetting (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateABFeatureTestConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateBattleMatters (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateBattleRoyale (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateBlueprints (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateClanProfile (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateCollectionsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateEULA (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateEasyTankEquipConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateEpic (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateEventBattles (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateExchangeRates (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateGiftSystemConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateIngameTournamentConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateLimitedUIConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateLootBoxSystemConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateMapbox (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updatePeripheryRoutingConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updatePersonalReserves (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updatePlayLimitsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updatePreModerationConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateProgressiveReward (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateRanked (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateReactiveCommunicationConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateReferralProgramConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateSeniorityAwards (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateShop (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateSquadBonus (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateSteamShadeConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateTournamentsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateUILogging (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateUnitAssemblerConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateW2GTConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateWgcg (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateWgnp (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings._ServerSettings__updateWinbackConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.clear (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.elenUpdateInterval (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getAchievements20GeneralConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getActiveTestConfirmationConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getAdditionalBonusConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getBattlePassConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getBlueprintsConvertSaleConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getClansConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getConfigModel (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getCrystalRewardConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getCustomizationQuestsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getDailyQuestConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getDisabledPMOperations (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getDisabledPersonalMissions (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getDogTagsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getEasyTankEquip (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getHeroVehicles (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getLootBoxConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getLootBoxSystemConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getLootBoxesTooltipConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getMagneticAutoAimConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getMarathonConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getMiscGUISettings (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getOptionalDevicesUsageConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getPetSystemConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getPiggyBankConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getPreferredMapsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getPremQuestsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getPremiumCreditsBonus (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getPremiumXPBonus (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getProgressiveRewardConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getRandomBattleLevelsForDemonstrator (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getRandomMapsForDemonstrator (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getReactiveCommunicationConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getSeniorityAwardsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getSettings (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getSquadRestrictions (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.getTradeInConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isAnonymizerEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isAutoSellCheckBoxEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isBattleBoostersEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isBattleNotifierEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isBlueprintDataChangedInDiff (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isChatEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isCollectorVehicleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isCommandBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isCrewBooksPurchaseEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isCrewBooksSaleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isCustomizationEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isDogTagComponentUnlockingEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isDogTagCustomizationScreenEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isDogTagEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isDogTagInBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isDogTagInPostBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isDogTagsBattleMarkerEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isElenEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isEpicBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isEpicRandomAchievementsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isEpicRandomEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isEpicRandomMarkOfMasteryEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isEpicRandomMarksOnGunEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isFieldPostEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isGlobalMapEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isHangarGeneralChatEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isHofEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isJunkCrewConversionEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isLeaguesEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isLegacyModeSelectorEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isLinkWithHoFEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isLootBoxEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isLootBoxesEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isManualEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isMapsTrainingEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isMentoringLicenseEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isNationChangeEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isOffersEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isPMBattleProgressEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isPersonalMissionsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isPhysicsSoundEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isPlayerSubscriptionsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isPreferredMapsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isPremiumInPostBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isPromoLoggingEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isReferralProgramEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isSandboxEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isSessionStatsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isShopDataChangedInDiff (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isSkillComponentsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isStorageEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isStrongholdsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isTankmanRestoreEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isTelecomRentalsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isTournamentEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isTrainingBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isTrophyDevicesEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isVehicleComparingEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isVehicleRestoreEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.isWTREnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.recertificationFormState (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.rewardBookId (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.set (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.update (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_METHOD → helpers.server_settings.ServerSettings.xppToConvert (Runtime class dictionary)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.abFeatureTestConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.advancedAchievementsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.battleMattersConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.battleRoyale (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.blueprintsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.bwHallOfFame (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.challengesConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.clanProfile (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.collectionsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.eSportCurrentSeason (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.epicBattles (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.epicMetaGame (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.eula (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.eventBattlesConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.exchangeRates (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.fileServer (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.frontline (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.giftSystemConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.ingameTournamentConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.limitedUIConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.liveOpsWebEventsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.lootBoxesTooltipConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.mapbox (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.pbhConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.peripheryRoutingConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.personalReservesConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.playLimitsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.preModerationConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.prestigeConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.prestigeMilestonesConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.productCatalog (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.rankedBattles (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.referralProgramConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.regionals (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.roaming (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.shop (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.spgRedesignFeatures (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.squadPremiumBonus (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.steamShadeConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.stronghold (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.telecomConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.tournament (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.uiLogging (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.unitAssemblerConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.vehiclePostProgression (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.w2gtConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.wgcg (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.wgnp (Runtime property descriptor)
- helpers.server_settings.ServerSettings — DECLARES_PROPERTY → helpers.server_settings.ServerSettings.winbackConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.server_settings.SwitchState — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.VehiclePostProgressionConfig — DECLARES_METHOD → helpers.server_settings.VehiclePostProgressionConfig.defaults (Runtime class dictionary)
- helpers.server_settings.VehiclePostProgressionConfig — DECLARES_METHOD → helpers.server_settings.VehiclePostProgressionConfig.isSetupSwitchEnabled (Runtime class dictionary)
- helpers.server_settings.VehiclePostProgressionConfig — DECLARES_METHOD → helpers.server_settings.VehiclePostProgressionConfig.replace (Runtime class dictionary)
- helpers.server_settings.VehiclePostProgressionConfig — DECLARES_PROPERTY → helpers.server_settings.VehiclePostProgressionConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.VehiclePostProgressionConfig — DECLARES_PROPERTY → helpers.server_settings.VehiclePostProgressionConfig.isRoleSlotEnabled (Runtime property descriptor)
- helpers.server_settings.VehiclePostProgressionConfig — INHERITS → helpers.server_settings._VehiclePostProgression (Runtime class __bases__)
- helpers.server_settings.WinbackConfig — DECLARES_METHOD → helpers.server_settings.WinbackConfig.asDict (Runtime class dictionary)
- helpers.server_settings.WinbackConfig — DECLARES_METHOD → helpers.server_settings.WinbackConfig.defaults (Runtime class dictionary)
- helpers.server_settings.WinbackConfig — DECLARES_METHOD → helpers.server_settings.WinbackConfig.replace (Runtime class dictionary)
- helpers.server_settings.WinbackConfig — INHERITS → helpers.server_settings.WinbackConfig (Runtime class __bases__)
- helpers.server_settings._ABFeatureTestConfig — DECLARES_METHOD → helpers.server_settings._ABFeatureTestConfig.asDict (Runtime class dictionary)
- helpers.server_settings._ABFeatureTestConfig — DECLARES_METHOD → helpers.server_settings._ABFeatureTestConfig.defaults (Runtime class dictionary)
- helpers.server_settings._ABFeatureTestConfig — DECLARES_METHOD → helpers.server_settings._ABFeatureTestConfig.replace (Runtime class dictionary)
- helpers.server_settings._ABFeatureTestConfig — INHERITS → helpers.server_settings._ABFeatureTestConfig (Runtime class __bases__)
- helpers.server_settings._AdvancedAchievementsConfig — DECLARES_METHOD → helpers.server_settings._AdvancedAchievementsConfig.asDict (Runtime class dictionary)
- helpers.server_settings._AdvancedAchievementsConfig — DECLARES_METHOD → helpers.server_settings._AdvancedAchievementsConfig.defaults (Runtime class dictionary)
- helpers.server_settings._AdvancedAchievementsConfig — DECLARES_METHOD → helpers.server_settings._AdvancedAchievementsConfig.replace (Runtime class dictionary)
- helpers.server_settings._AdvancedAchievementsConfig — INHERITS → helpers.server_settings._AdvancedAchievementsConfig (Runtime class __bases__)
- helpers.server_settings._BattleMattersConfig — DECLARES_METHOD → helpers.server_settings._BattleMattersConfig.asDict (Runtime class dictionary)
- helpers.server_settings._BattleMattersConfig — DECLARES_METHOD → helpers.server_settings._BattleMattersConfig.defaults (Runtime class dictionary)
- helpers.server_settings._BattleMattersConfig — DECLARES_METHOD → helpers.server_settings._BattleMattersConfig.replace (Runtime class dictionary)
- helpers.server_settings._BattleMattersConfig — INHERITS → helpers.server_settings._BattleMattersConfig (Runtime class __bases__)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.allowConversion (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.countAndDiscountByLevels (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.defaults (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.enabled (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.getAllianceConversionCoeffs (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.getFragmentCount (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.getFragmentDiscount (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.getRequiredFragmentsForConversion (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.isBlueprintModeChange (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.isBlueprintsAvailable (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConfig.useBlueprints (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig — INHERITS → helpers.server_settings._BlueprintsConfig (Runtime class __bases__)
- helpers.server_settings._BlueprintsConvertSaleConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConvertSaleConfig.asDict (Runtime class dictionary)
- helpers.server_settings._BlueprintsConvertSaleConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConvertSaleConfig.getOptions (Runtime class dictionary)
- helpers.server_settings._BlueprintsConvertSaleConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConvertSaleConfig.isEnabled (Runtime class dictionary)
- helpers.server_settings._BlueprintsConvertSaleConfig — DECLARES_METHOD → helpers.server_settings._BlueprintsConvertSaleConfig.replace (Runtime class dictionary)
- helpers.server_settings._BlueprintsConvertSaleConfig — INHERITS → helpers.server_settings._BlueprintsConvertSaleConfig (Runtime class __bases__)
- helpers.server_settings._BwHallOfFame — DECLARES_METHOD → helpers.server_settings._BwHallOfFame.defaults (Runtime class dictionary)
- helpers.server_settings._BwHallOfFame — INHERITS → helpers.server_settings._BwHallOfFame (Runtime class __bases__)
- helpers.server_settings._BwProductCatalog — DECLARES_METHOD → helpers.server_settings._BwProductCatalog.defaults (Runtime class dictionary)
- helpers.server_settings._BwProductCatalog — INHERITS → helpers.server_settings._BwProductCatalog (Runtime class __bases__)
- helpers.server_settings._BwShop — DECLARES_METHOD → helpers.server_settings._BwShop.replace (Runtime class dictionary)
- helpers.server_settings._BwShop — INHERITS → helpers.server_settings._BwShop (Runtime class __bases__)
- helpers.server_settings._ClanProfile — DECLARES_METHOD → helpers.server_settings._ClanProfile.defaults (Runtime class dictionary)
- helpers.server_settings._ClanProfile — DECLARES_METHOD → helpers.server_settings._ClanProfile.isEnabled (Runtime class dictionary)
- helpers.server_settings._ClanProfile — INHERITS → helpers.server_settings._ClanProfile (Runtime class __bases__)
- helpers.server_settings._ESportCurrentSeason — DECLARES_METHOD → helpers.server_settings._ESportCurrentSeason.defaults (Runtime class dictionary)
- helpers.server_settings._ESportCurrentSeason — DECLARES_METHOD → helpers.server_settings._ESportCurrentSeason.getFinishTime (Runtime class dictionary)
- helpers.server_settings._ESportCurrentSeason — DECLARES_METHOD → helpers.server_settings._ESportCurrentSeason.getID (Runtime class dictionary)
- helpers.server_settings._ESportCurrentSeason — DECLARES_METHOD → helpers.server_settings._ESportCurrentSeason.getStartTime (Runtime class dictionary)
- helpers.server_settings._ESportCurrentSeason — INHERITS → helpers.server_settings._ESportSeason (Runtime class __bases__)
- helpers.server_settings._EULA — DECLARES_METHOD → helpers.server_settings._EULA.defaults (Runtime class dictionary)
- helpers.server_settings._EULA — DECLARES_METHOD → helpers.server_settings._EULA.isDemoAccEnabled (Runtime class dictionary)
- helpers.server_settings._EULA — DECLARES_METHOD → helpers.server_settings._EULA.isEnabled (Runtime class dictionary)
- helpers.server_settings._EULA — DECLARES_METHOD → helpers.server_settings._EULA.isSteamAccEnabled (Runtime class dictionary)
- helpers.server_settings._EULA — INHERITS → helpers.server_settings._EULA (Runtime class __bases__)
- helpers.server_settings._EpicMetaGameConfig — DECLARES_METHOD → helpers.server_settings._EpicMetaGameConfig.asDict (Runtime class dictionary)
- helpers.server_settings._EpicMetaGameConfig — DECLARES_METHOD → helpers.server_settings._EpicMetaGameConfig.replace (Runtime class dictionary)
- helpers.server_settings._EpicMetaGameConfig — INHERITS → helpers.server_settings._EpicMetaGameConfig (Runtime class __bases__)
- helpers.server_settings._EventBattlesConfig — DECLARES_METHOD → helpers.server_settings._EventBattlesConfig.asDict (Runtime class dictionary)
- helpers.server_settings._EventBattlesConfig — DECLARES_METHOD → helpers.server_settings._EventBattlesConfig.defaults (Runtime class dictionary)
- helpers.server_settings._EventBattlesConfig — DECLARES_METHOD → helpers.server_settings._EventBattlesConfig.replace (Runtime class dictionary)
- helpers.server_settings._EventBattlesConfig — INHERITS → helpers.server_settings._EventBattlesConfig (Runtime class __bases__)
- helpers.server_settings._ExchangeRatesConfig — DECLARES_METHOD → helpers.server_settings._ExchangeRatesConfig.asDict (Runtime class dictionary)
- helpers.server_settings._ExchangeRatesConfig — DECLARES_METHOD → helpers.server_settings._ExchangeRatesConfig.replace (Runtime class dictionary)
- helpers.server_settings._ExchangeRatesConfig — INHERITS → helpers.server_settings._ExchangeRatesConfig (Runtime class __bases__)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings._FileServerSettings__getUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.defaults (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getClanEmblem64x64VehicleUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getClanEmblemBySize (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getCollectionsContentConfigUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getGameLoadingConfigUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getMissionsDecorationUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getMissionsTokenDescrsUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getMissionsTokenImageUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getOffersRootUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getRareAchievement128x128Url (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getRareAchievement67x71Url (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getRareAchievementTextsUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getServiceRecordCustomizationRootUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — DECLARES_METHOD → helpers.server_settings._FileServerSettings.getUrls (Runtime class dictionary)
- helpers.server_settings._FileServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings._FrontlineSettings — DECLARES_METHOD → helpers.server_settings._FrontlineSettings.defaults (Runtime class dictionary)
- helpers.server_settings._FrontlineSettings — INHERITS → helpers.server_settings._FrontlineSettings (Runtime class __bases__)
- helpers.server_settings._IngameTournamentConfigByTournamentType — DECLARES_METHOD → helpers.server_settings._IngameTournamentConfigByTournamentType._preprocessData (Runtime class dictionary)
- helpers.server_settings._IngameTournamentConfigByTournamentType — DECLARES_METHOD → helpers.server_settings._IngameTournamentConfigByTournamentType.defaults (Runtime class dictionary)
- helpers.server_settings._IngameTournamentConfigByTournamentType — INHERITS → helpers.server_settings.SettingsBlock (Runtime class __bases__)
- helpers.server_settings._IngameTournamentConfig — DECLARES_METHOD → helpers.server_settings._IngameTournamentConfig._preprocessData (Runtime class dictionary)
- helpers.server_settings._IngameTournamentConfig — DECLARES_METHOD → helpers.server_settings._IngameTournamentConfig.defaults (Runtime class dictionary)
- helpers.server_settings._IngameTournamentConfig — INHERITS → helpers.server_settings.SettingsBlock (Runtime class __bases__)
- helpers.server_settings._IngameTournamentShopConfig — DECLARES_METHOD → helpers.server_settings._IngameTournamentShopConfig._preprocessData (Runtime class dictionary)
- helpers.server_settings._IngameTournamentShopConfig — DECLARES_METHOD → helpers.server_settings._IngameTournamentShopConfig.defaults (Runtime class dictionary)
- helpers.server_settings._IngameTournamentShopConfig — INHERITS → helpers.server_settings.SettingsBlock (Runtime class __bases__)
- helpers.server_settings._IngameTournamentShowmatchConfig — DECLARES_METHOD → helpers.server_settings._IngameTournamentShowmatchConfig.defaults (Runtime class dictionary)
- helpers.server_settings._IngameTournamentShowmatchConfig — INHERITS → helpers.server_settings.SettingsBlock (Runtime class __bases__)
- helpers.server_settings._LimitedUIConfig — DECLARES_METHOD → helpers.server_settings._LimitedUIConfig.asDict (Runtime class dictionary)
- helpers.server_settings._LimitedUIConfig — DECLARES_METHOD → helpers.server_settings._LimitedUIConfig.defaults (Runtime class dictionary)
- helpers.server_settings._LimitedUIConfig — DECLARES_METHOD → helpers.server_settings._LimitedUIConfig.hasRules (Runtime class dictionary)
- helpers.server_settings._LimitedUIConfig — DECLARES_METHOD → helpers.server_settings._LimitedUIConfig.replace (Runtime class dictionary)
- helpers.server_settings._LimitedUIConfig — INHERITS → helpers.server_settings._LimitedUIConfig (Runtime class __bases__)
- helpers.server_settings._LootBoxSystemConfig — DECLARES_METHOD → helpers.server_settings._LootBoxSystemConfig._LootBoxSystemConfig__packEventConfigs (Runtime class dictionary)
- helpers.server_settings._LootBoxSystemConfig — DECLARES_METHOD → helpers.server_settings._LootBoxSystemConfig.replace (Runtime class dictionary)
- helpers.server_settings._LootBoxSystemConfig — INHERITS → helpers.server_settings._LootBoxSystemConfig (Runtime class __bases__)
- helpers.server_settings._MapboxConfig — DECLARES_METHOD → helpers.server_settings._MapboxConfig.asDict (Runtime class dictionary)
- helpers.server_settings._MapboxConfig — DECLARES_METHOD → helpers.server_settings._MapboxConfig.defaults (Runtime class dictionary)
- helpers.server_settings._MapboxConfig — DECLARES_METHOD → helpers.server_settings._MapboxConfig.replace (Runtime class dictionary)
- helpers.server_settings._MapboxConfig — INHERITS → helpers.server_settings._MapboxConfig (Runtime class __bases__)
- helpers.server_settings._PreBattleHighlightsConfig — DECLARES_METHOD → helpers.server_settings._PreBattleHighlightsConfig.defaults (Runtime class dictionary)
- helpers.server_settings._PreBattleHighlightsConfig — DECLARES_METHOD → helpers.server_settings._PreBattleHighlightsConfig.replace (Runtime class dictionary)
- helpers.server_settings._PreBattleHighlightsConfig — INHERITS → helpers.server_settings.PreBattleHighlightsConfig (Runtime class __bases__)
- helpers.server_settings._ProgressiveReward — DECLARES_METHOD → helpers.server_settings._ProgressiveReward.replace (Runtime class dictionary)
- helpers.server_settings._ProgressiveReward — INHERITS → helpers.server_settings._ProgressiveReward (Runtime class __bases__)
- helpers.server_settings._ReactiveCommunicationConfig — DECLARES_METHOD → helpers.server_settings._ReactiveCommunicationConfig.asDict (Runtime class dictionary)
- helpers.server_settings._ReactiveCommunicationConfig — INHERITS → helpers.server_settings._ReactiveCommunicationConfig (Runtime class __bases__)
- helpers.server_settings._RegionalSettings — DECLARES_METHOD → helpers.server_settings._RegionalSettings.defaults (Runtime class dictionary)
- helpers.server_settings._RegionalSettings — DECLARES_METHOD → helpers.server_settings._RegionalSettings.getDayStartingTime (Runtime class dictionary)
- helpers.server_settings._RegionalSettings — DECLARES_METHOD → helpers.server_settings._RegionalSettings.getGameDayStartingTime (Runtime class dictionary)
- helpers.server_settings._RegionalSettings — DECLARES_METHOD → helpers.server_settings._RegionalSettings.getWeekStartingDay (Runtime class dictionary)
- helpers.server_settings._RegionalSettings — INHERITS → helpers.server_settings._RegionalSettings (Runtime class __bases__)
- helpers.server_settings._ServerInfo — DECLARES_METHOD → helpers.server_settings._ServerInfo.isPlayerHome (Runtime class dictionary)
- helpers.server_settings._ServerInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings._SpgRedesignFeatures — DECLARES_METHOD → helpers.server_settings._SpgRedesignFeatures.defaults (Runtime class dictionary)
- helpers.server_settings._SpgRedesignFeatures — DECLARES_METHOD → helpers.server_settings._SpgRedesignFeatures.isStunEnabled (Runtime class dictionary)
- helpers.server_settings._SpgRedesignFeatures — INHERITS → helpers.server_settings._SpgRedesignFeatures (Runtime class __bases__)
- helpers.server_settings._SquadPremiumBonus — DECLARES_METHOD → helpers.server_settings._SquadPremiumBonus._SquadPremiumBonus__extractFields (Runtime class dictionary)
- helpers.server_settings._SquadPremiumBonus — DECLARES_METHOD → helpers.server_settings._SquadPremiumBonus.create (Runtime class dictionary)
- helpers.server_settings._SquadPremiumBonus — DECLARES_METHOD → helpers.server_settings._SquadPremiumBonus.defaults (Runtime class dictionary)
- helpers.server_settings._SquadPremiumBonus — DECLARES_METHOD → helpers.server_settings._SquadPremiumBonus.replace (Runtime class dictionary)
- helpers.server_settings._SquadPremiumBonus — INHERITS → helpers.server_settings._SquadPremiumBonus (Runtime class __bases__)
- helpers.server_settings._SteamShadeConfig — DECLARES_METHOD → helpers.server_settings._SteamShadeConfig.asDict (Runtime class dictionary)
- helpers.server_settings._SteamShadeConfig — DECLARES_METHOD → helpers.server_settings._SteamShadeConfig.defaults (Runtime class dictionary)
- helpers.server_settings._SteamShadeConfig — DECLARES_METHOD → helpers.server_settings._SteamShadeConfig.replace (Runtime class dictionary)
- helpers.server_settings._SteamShadeConfig — INHERITS → helpers.server_settings._SteamShadeConfig (Runtime class __bases__)
- helpers.server_settings._StrongholdSettings — DECLARES_METHOD → helpers.server_settings._StrongholdSettings.defaults (Runtime class dictionary)
- helpers.server_settings._StrongholdSettings — INHERITS → helpers.server_settings._StrongholdSettings (Runtime class __bases__)
- helpers.server_settings._TelecomConfig — DECLARES_METHOD → helpers.server_settings._TelecomConfig.defaults (Runtime class dictionary)
- helpers.server_settings._TelecomConfig — DECLARES_METHOD → helpers.server_settings._TelecomConfig.getInternetProvider (Runtime class dictionary)
- helpers.server_settings._TelecomConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings._TournamentSettings — DECLARES_METHOD → helpers.server_settings._TournamentSettings.defaults (Runtime class dictionary)
- helpers.server_settings._TournamentSettings — DECLARES_METHOD → helpers.server_settings._TournamentSettings.replace (Runtime class dictionary)
- helpers.server_settings._TournamentSettings — INHERITS → helpers.server_settings._TournamentSettings (Runtime class __bases__)
- helpers.server_settings._UILogging — DECLARES_METHOD → helpers.server_settings._UILogging.defaults (Runtime class dictionary)
- helpers.server_settings._UILogging — DECLARES_METHOD → helpers.server_settings._UILogging.isEnabled (Runtime class dictionary)
- helpers.server_settings._UILogging — INHERITS → helpers.server_settings._UILogging (Runtime class __bases__)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.asDict (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.defaults (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.getAllowedTankLevels (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.getConfigOfQueue (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.getExtendTierFilter (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.isAssemblingEnabled (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.isPrebattleSupported (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.isTankLevelPreferenceEnabled (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.isVoicePreferenceEnabled (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — DECLARES_METHOD → helpers.server_settings._UnitAssemblerConfig.replace (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig — INHERITS → helpers.server_settings._UnitAssemblerConfig (Runtime class __bases__)
- helpers.server_settings._W2GTConfig — DECLARES_METHOD → helpers.server_settings._W2GTConfig.asDict (Runtime class dictionary)
- helpers.server_settings._W2GTConfig — DECLARES_METHOD → helpers.server_settings._W2GTConfig.getTimeLimitByStage (Runtime class dictionary)
- helpers.server_settings._W2GTConfig — DECLARES_METHOD → helpers.server_settings._W2GTConfig.replace (Runtime class dictionary)
- helpers.server_settings._W2GTConfig — INHERITS → helpers.server_settings._W2GTConfig (Runtime class __bases__)
- helpers.server_settings._Wgcg — DECLARES_METHOD → helpers.server_settings._Wgcg.defaults (Runtime class dictionary)
- helpers.server_settings._Wgcg — DECLARES_METHOD → helpers.server_settings._Wgcg.getAccessorType (Runtime class dictionary)
- helpers.server_settings._Wgcg — DECLARES_METHOD → helpers.server_settings._Wgcg.getGateUrl (Runtime class dictionary)
- helpers.server_settings._Wgcg — DECLARES_METHOD → helpers.server_settings._Wgcg.getLoginOnStart (Runtime class dictionary)
- helpers.server_settings._Wgcg — DECLARES_METHOD → helpers.server_settings._Wgcg.isEnabled (Runtime class dictionary)
- helpers.server_settings._Wgcg — DECLARES_METHOD → helpers.server_settings._Wgcg.isJwtEnabled (Runtime class dictionary)
- helpers.server_settings._Wgcg — INHERITS → helpers.server_settings._Wgcg (Runtime class __bases__)
- helpers.server_settings._Wgnp — DECLARES_METHOD → helpers.server_settings._Wgnp.defaults (Runtime class dictionary)
- helpers.server_settings._Wgnp — DECLARES_METHOD → helpers.server_settings._Wgnp.getUrl (Runtime class dictionary)
- helpers.server_settings._Wgnp — DECLARES_METHOD → helpers.server_settings._Wgnp.isEnabled (Runtime class dictionary)
- helpers.server_settings._Wgnp — DECLARES_METHOD → helpers.server_settings._Wgnp.isRenameApiEnabled (Runtime class dictionary)
- helpers.server_settings._Wgnp — INHERITS → helpers.server_settings._Wgnp (Runtime class __bases__)
- helpers.server_settings._crystalRewardConfigSection — INHERITS → helpers.server_settings._crystalRewardConfigSection (Runtime class __bases__)
- helpers.server_settings._crystalRewardInfo — DECLARES_METHOD → helpers.server_settings._crystalRewardInfo._asdict (Runtime class dictionary)
- helpers.server_settings._crystalRewardInfo — DECLARES_METHOD → helpers.server_settings._crystalRewardInfo._make (Runtime class dictionary)
- helpers.server_settings._crystalRewardInfo — DECLARES_METHOD → helpers.server_settings._crystalRewardInfo._replace (Runtime class dictionary)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.arenaType (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.firstTopLength (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.level (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.loseTop10 (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.loseTop3 (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.topLength (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.vehTypeCompDescr (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.winTop10 (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — DECLARES_PROPERTY → helpers.server_settings._crystalRewardInfo.winTop3 (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.server_settings._crystalRewardsConfig — DECLARES_METHOD → helpers.server_settings._crystalRewardsConfig._crystalRewardsConfig__isCrystalEarnPossible (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig — DECLARES_METHOD → helpers.server_settings._crystalRewardsConfig._crystalRewardsConfig__makeRewardInfo (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig — DECLARES_METHOD → helpers.server_settings._crystalRewardsConfig.getLevelsRewardInfoData (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig — DECLARES_METHOD → helpers.server_settings._crystalRewardsConfig.getVehiclesRewardInfoData (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig — DECLARES_METHOD → helpers.server_settings._crystalRewardsConfig.isCrystalEarnPossible (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig — INHERITS → helpers.server_settings._crystalRewardsConfig (Runtime class __bases__)
- helpers.server_settings.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.server_settings.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- helpers.server_settings — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.server_settings — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- helpers.server_settings — IMPORTS → constants (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → copy (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → functools (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → items.vehicles (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → logging (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → pet_system_common.pet_constants (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → post_progression_common (Runtime module namespace reference)
- helpers.server_settings — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:52Z | runtime_introspection | Read-only REPL inventory: 689 symbols and 673 relationships.
