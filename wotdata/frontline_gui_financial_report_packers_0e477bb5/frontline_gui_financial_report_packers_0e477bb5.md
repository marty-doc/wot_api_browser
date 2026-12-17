# frontline.gui.financial_report_packers runtime API

- Module: frontline.gui.financial_report_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:05Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### frontline.gui.financial_report_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AUTO_EQUIP_CRYSTALS", 
    "CurrenciesConstants", 
    "CurrencyRecord", 
    "DetailedCurrencyPacker", 
    "EVENT_CRYSTALS", 
    "FinancialRecordValues", 
    "FrontlineCreditsStatisticsPacker", 
    "FrontlineCrystalsDetailsPacker", 
    "FrontlineDetailedCurrencyPacker", 
    "FrontlineFreeXpDetailsPacker", 
    "FrontlineGoldStatisticsPacker", 
    "FrontlineXpDetailsPacker", 
    "ORIGINAL_CRYSTALS", 
    "R", 
    "RANK_BONUS_XP", 
    "RecordsIterator", 
    "SoftException", 
    "TOTAL_CRYSTALS", 
    "absolute_import", 
    "common_records", 
    "credits_records", 
    "first", 
    "free_xp_records", 
    "getBaseAccountValue", 
    "getDirectFreeXpRecords", 
    "getDirectMoneyRecords", 
    "getDirectXpRecords", 
    "getPremiumAccountValue", 
    "gold_records", 
    "lzip", 
    "xp_records", 
    "zip_longest"
  ]
}

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS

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

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS", 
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

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS", 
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

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS", 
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

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS", 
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

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS", 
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

### frontline.gui.financial_report_packers.AUTO_EQUIP_CRYSTALS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrenciesConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "FREE_XP", 
    "GOLD", 
    "MULTY_FREE_XP", 
    "MULTY_XP", 
    "TMEN_XP", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.financial_report_packers.CurrencyRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CurrencyRecord(recordNames, subtractRecords, baseAccountValueExtractor, premiumAccountValueExtractor, detailsValuesExtractors, capsToBeChecked, paramName, label, modifiers, showZeroValue, currencyType)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "baseAccountValueExtractor", 
    "capsToBeChecked", 
    "currencyType", 
    "detailsValuesExtractors", 
    "label", 
    "modifiers", 
    "paramName", 
    "premiumAccountValueExtractor", 
    "recordNames", 
    "showZeroValue", 
    "subtractRecords"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.financial_report_packers.CurrencyRecord._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord", 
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

### frontline.gui.financial_report_packers.CurrencyRecord._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyRecord object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord", 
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

### frontline.gui.financial_report_packers.CurrencyRecord._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyRecord object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord", 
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

### frontline.gui.financial_report_packers.CurrencyRecord.baseAccountValueExtractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.capsToBeChecked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.currencyType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.detailsValuesExtractors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.paramName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.premiumAccountValueExtractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.recordNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.showZeroValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.CurrencyRecord.subtractRecords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_EXTRACTORS", 
    "_TOTAL", 
    "_createRecordModel", 
    "_fillRecords", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "_getValues", 
    "_packAdditionalValues", 
    "_packGroup", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ICurrencyPacker"
  ]
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._createRecordModel

- Kind: method
- Signature: (cls, battleResults, record, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "battleResults", 
      "record", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._fillRecords

- Kind: method
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "recordsModel", 
      "battleResults", 
      "records", 
      "recordsConfigs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._getValues

- Kind: method
- Signature: (battleResults, record, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "battleResults", 
      "record", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._packAdditionalValues

- Kind: method
- Signature: (model, battleResults, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "battleResults", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._packGroup

- Kind: method
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "model", 
      "records", 
      "battleResults", 
      "recordsConfigsExtractor", 
      "sourceConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.DetailedCurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.EVENT_CRYSTALS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.FinancialRecordValues

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FinancialRecordValues(baseAccountValue, premiumAccountValue, additionalValue, extraValue, baseAccountValueWithWotPlus, premiumAccountValueWithWotPlus)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "additionalValue", 
    "baseAccountValue", 
    "baseAccountValueWithWotPlus", 
    "extraValue", 
    "premiumAccountValue", 
    "premiumAccountValueWithWotPlus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.financial_report_packers.FinancialRecordValues._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues", 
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

### frontline.gui.financial_report_packers.FinancialRecordValues._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FinancialRecordValues object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues", 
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

### frontline.gui.financial_report_packers.FinancialRecordValues._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FinancialRecordValues object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues", 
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

### frontline.gui.financial_report_packers.FinancialRecordValues.additionalValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

### frontline.gui.financial_report_packers.FinancialRecordValues.baseAccountValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

### frontline.gui.financial_report_packers.FinancialRecordValues.baseAccountValueWithWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

### frontline.gui.financial_report_packers.FinancialRecordValues.extraValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

### frontline.gui.financial_report_packers.FinancialRecordValues.premiumAccountValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

### frontline.gui.financial_report_packers.FinancialRecordValues.premiumAccountValueWithWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

### frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker.packModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults", 
      "vehIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.FrontlineXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.financial_report_packers.FrontlineXpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineXpDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.ORIGINAL_CRYSTALS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.RANK_BONUS_XP

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.RecordsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_indexes", 
    "_rebuild", 
    "_seq", 
    "_sum", 
    "addRecords", 
    "findRecord", 
    "getFactor", 
    "getRecord", 
    "next"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

### frontline.gui.financial_report_packers.RecordsIterator._rebuild

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.RecordsIterator._sum

- Kind: method
- Signature: (self, method, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 7, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.RecordsIterator.addRecords

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.RecordsIterator.findRecord

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.RecordsIterator.getFactor

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.RecordsIterator.getRecord

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.RecordsIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.SoftException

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

### frontline.gui.financial_report_packers.TOTAL_CRYSTALS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### frontline.gui.financial_report_packers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.getBaseAccountValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "records", 
      "recordConfig", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/value_extractors.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.getDirectFreeXpRecords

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
    "filename": "scripts/client/gui/battle_results/pbs_helpers/economics.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.getDirectMoneyRecords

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
    "filename": "scripts/client/gui/battle_results/pbs_helpers/economics.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.getDirectXpRecords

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
    "filename": "scripts/client/gui/battle_results/pbs_helpers/economics.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.getPremiumAccountValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "records", 
      "recordConfig", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/value_extractors.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.financial_report_packers.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

### frontline.gui.financial_report_packers.zip_longest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.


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

- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- frontline.gui.financial_report_packers.CurrenciesConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_METHOD → frontline.gui.financial_report_packers.CurrencyRecord._asdict (Runtime class dictionary)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_METHOD → frontline.gui.financial_report_packers.CurrencyRecord._make (Runtime class dictionary)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_METHOD → frontline.gui.financial_report_packers.CurrencyRecord._replace (Runtime class dictionary)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.currencyType (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.label (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.modifiers (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.paramName (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.recordNames (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.showZeroValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → frontline.gui.financial_report_packers.CurrencyRecord.subtractRecords (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.DetailedCurrencyPacker._createRecordModel (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.DetailedCurrencyPacker._fillRecords (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.DetailedCurrencyPacker._getEarnedConfig (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.DetailedCurrencyPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.DetailedCurrencyPacker._getValues (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.DetailedCurrencyPacker._packAdditionalValues (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.DetailedCurrencyPacker._packGroup (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.DetailedCurrencyPacker.packModel (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_METHOD → frontline.gui.financial_report_packers.FinancialRecordValues._asdict (Runtime class dictionary)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_METHOD → frontline.gui.financial_report_packers.FinancialRecordValues._make (Runtime class dictionary)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_METHOD → frontline.gui.financial_report_packers.FinancialRecordValues._replace (Runtime class dictionary)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_PROPERTY → frontline.gui.financial_report_packers.FinancialRecordValues.additionalValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_PROPERTY → frontline.gui.financial_report_packers.FinancialRecordValues.baseAccountValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_PROPERTY → frontline.gui.financial_report_packers.FinancialRecordValues.baseAccountValueWithWotPlus (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_PROPERTY → frontline.gui.financial_report_packers.FinancialRecordValues.extraValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_PROPERTY → frontline.gui.financial_report_packers.FinancialRecordValues.premiumAccountValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues — DECLARES_PROPERTY → frontline.gui.financial_report_packers.FinancialRecordValues.premiumAccountValueWithWotPlus (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker.packModel (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineXpDetailsPacker — DECLARES_METHOD → frontline.gui.financial_report_packers.FrontlineXpDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineXpDetailsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.RecordsIterator — DECLARES_METHOD → frontline.gui.financial_report_packers.RecordsIterator._rebuild (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator — DECLARES_METHOD → frontline.gui.financial_report_packers.RecordsIterator._sum (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator — DECLARES_METHOD → frontline.gui.financial_report_packers.RecordsIterator.addRecords (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator — DECLARES_METHOD → frontline.gui.financial_report_packers.RecordsIterator.findRecord (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator — DECLARES_METHOD → frontline.gui.financial_report_packers.RecordsIterator.getFactor (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator — DECLARES_METHOD → frontline.gui.financial_report_packers.RecordsIterator.getRecord (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator — DECLARES_METHOD → frontline.gui.financial_report_packers.RecordsIterator.next (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator — INHERITS → gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- frontline.gui.financial_report_packers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- frontline.gui.financial_report_packers.zip_longest — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.financial_report_packers — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- frontline.gui.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.common_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.credits_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.free_xp_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.gold_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.xp_records (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:05Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 72 relationships.
