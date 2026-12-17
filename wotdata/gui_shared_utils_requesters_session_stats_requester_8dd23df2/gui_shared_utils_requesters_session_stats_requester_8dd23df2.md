# gui.shared.utils.requesters.session_stats_requester runtime API

- Module: gui.shared.utils.requesters.session_stats_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:41Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.session_stats_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AbstractSyncDataRequester", 
    "BaseAccountStats", 
    "BaseStats", 
    "BaseVehicleStats", 
    "BigWorld", 
    "CreditsDetails", 
    "CrystalDetails", 
    "IRandomAccountStats", 
    "IRandomVehStats", 
    "ISessionStatsRequester", 
    "ISettingsCore", 
    "RandomAccountStats", 
    "RandomVehStats", 
    "RatioValue", 
    "SessionStatsRequester", 
    "ValueWithDelta", 
    "_ARENA_TYPE_TO_RETURN_CLASS_MAP", 
    "_StatKind", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "viewitems"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.ARENA_BONUS_TYPE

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

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_sumRecords", 
    "averageVehicleLevel", 
    "creditsDetails", 
    "crystalDetails"
  ], 
  "bases": [
    "gui.shared.utils.requesters.session_stats_requester.BaseStats"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats._sumRecords

- Kind: method
- Signature: (data, *startWithStrings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.averageVehicleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.creditsDetails

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.crystalDetails

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "averageDamage", 
    "averageFrags", 
    "averageXp", 
    "battleCnt", 
    "blockedDamage", 
    "freeXP", 
    "helpDamage", 
    "incomeCredits", 
    "incomeCrystal", 
    "netCredits", 
    "netCrystal", 
    "ratioDamage", 
    "ratioKill", 
    "spotted", 
    "survivedRatio", 
    "winRate", 
    "wins", 
    "xp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.averageDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.averageFrags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.averageXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.battleCnt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.blockedDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.helpDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.incomeCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.incomeCrystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.netCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.netCrystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.ratioDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.ratioKill

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.survivedRatio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.winRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.wins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseStats.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.BaseStats"
}

### gui.shared.utils.requesters.session_stats_requester.BaseVehicleStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.session_stats_requester.BaseStats"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CreditsDetails(base, battlePayments, noPenalty, boosters, event, friendlyFireCompensation, squadBonus, aogasFactor, friendlyFirePenalty, autoRepair, autoLoad, autoEquip)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aogasFactor", 
    "autoEquip", 
    "autoLoad", 
    "autoRepair", 
    "base", 
    "battlePayments", 
    "boosters", 
    "event", 
    "friendlyFireCompensation", 
    "friendlyFirePenalty", 
    "noPenalty", 
    "squadBonus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails", 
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

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CreditsDetails object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails", 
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

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CreditsDetails object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails", 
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

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.aogasFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.battlePayments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.boosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.event

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.friendlyFireCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.friendlyFirePenalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.noPenalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CreditsDetails.squadBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CreditsDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CrystalDetails(base, achievement, event, autoEquip)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "achievement", 
    "autoEquip", 
    "base", 
    "event"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails", 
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

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CrystalDetails object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails", 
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

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CrystalDetails object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails", 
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

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails.achievement

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails.autoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

### gui.shared.utils.requesters.session_stats_requester.CrystalDetails.event

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.CrystalDetails"
}

### gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "wtr"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IBaseAccountStats"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats.wtr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats"
}

### gui.shared.utils.requesters.session_stats_requester.IRandomVehStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "wtr"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IBaseVehStats"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.IRandomVehStats.wtr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.IRandomVehStats"
}

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAccountStats", 
    "getAccountWtr", 
    "getStatsVehList", 
    "getVehiclesStats"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getAccountStats

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getAccountWtr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getStatsVehList

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getVehiclesStats

- Kind: method
- Signature: (self, arenaType, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaType", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore"
}

### gui.shared.utils.requesters.session_stats_requester.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.RandomAccountStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "wtr"
  ], 
  "bases": [
    "gui.shared.utils.requesters.session_stats_requester.BaseAccountStats", 
    "skeletons.gui.shared.utils.requesters.IRandomAccountStats"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.RandomAccountStats.wtr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RandomAccountStats"
}

### gui.shared.utils.requesters.session_stats_requester.RandomVehStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "wtr"
  ], 
  "bases": [
    "gui.shared.utils.requesters.session_stats_requester.BaseVehicleStats", 
    "skeletons.gui.shared.utils.requesters.IRandomVehStats"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.RandomVehStats.wtr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RandomVehStats"
}

### gui.shared.utils.requesters.session_stats_requester.RatioValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RatioValue(ratio, dealt, received)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dealt", 
    "ratio", 
    "received"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.RatioValue._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue", 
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

### gui.shared.utils.requesters.session_stats_requester.RatioValue._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RatioValue object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue", 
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

### gui.shared.utils.requesters.session_stats_requester.RatioValue._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RatioValue object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue", 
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

### gui.shared.utils.requesters.session_stats_requester.RatioValue.dealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

### gui.shared.utils.requesters.session_stats_requester.RatioValue.ratio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

### gui.shared.utils.requesters.session_stats_requester.RatioValue.received

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.RatioValue"
}

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SessionStatsRequester__getStats", 
    "_SessionStatsRequester__getWtr", 
    "_requestCache", 
    "getAccountStats", 
    "getAccountWtr", 
    "getStatsVehList", 
    "getVehiclesStats", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ISessionStatsRequester"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._SessionStatsRequester__getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "arenaType", 
      "statsKind", 
      "isVehStats", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "dayStat", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._SessionStatsRequester__getWtr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "data", 
      "arenaType", 
      "statsKind", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getAccountStats

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getAccountWtr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getStatsVehList

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getVehiclesStats

- Kind: method
- Signature: (self, arenaType, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaType", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValueWithDelta(value, delta)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "delta", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta", 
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

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValueWithDelta object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta", 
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

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValueWithDelta object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta", 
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

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta.delta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta"
}

### gui.shared.utils.requesters.session_stats_requester.ValueWithDelta.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.session_stats_requester.ValueWithDelta"
}

### gui.shared.utils.requesters.session_stats_requester._StatKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DAY_STAT", 
    "VEHICLE_DAY_STAT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.session_stats_requester.namedtuple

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

### gui.shared.utils.requesters.session_stats_requester.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.BaseAccountStats._sumRecords (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.averageVehicleLevel (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.creditsDetails (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseAccountStats.crystalDetails (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseAccountStats — INHERITS → gui.shared.utils.requesters.session_stats_requester.BaseStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.averageDamage (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.averageFrags (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.averageXp (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.battleCnt (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.blockedDamage (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.helpDamage (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.incomeCredits (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.incomeCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.netCredits (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.netCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.ratioDamage (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.ratioKill (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.spotted (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.survivedRatio (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.winRate (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.wins (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.BaseStats.xp (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.BaseStats — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.BaseVehicleStats — INHERITS → gui.shared.utils.requesters.session_stats_requester.BaseStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.CreditsDetails._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.CreditsDetails._make (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.CreditsDetails._replace (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.aogasFactor (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoEquip (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoLoad (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.autoRepair (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.base (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.battlePayments (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.boosters (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.event (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.friendlyFireCompensation (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.friendlyFirePenalty (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.noPenalty (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CreditsDetails.squadBonus (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CreditsDetails — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.CrystalDetails._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.CrystalDetails._make (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.CrystalDetails._replace (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CrystalDetails.achievement (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CrystalDetails.autoEquip (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CrystalDetails.base (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.CrystalDetails.event (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.CrystalDetails — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats.wtr (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.IRandomAccountStats — INHERITS → skeletons.gui.shared.utils.requesters.IBaseAccountStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.IRandomVehStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.IRandomVehStats.wtr (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.IRandomVehStats — INHERITS → skeletons.gui.shared.utils.requesters.IBaseVehStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getAccountStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getAccountWtr (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getStatsVehList (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester.getVehiclesStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISessionStatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.init (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.options (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomAccountStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.RandomAccountStats.wtr (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RandomAccountStats — INHERITS → gui.shared.utils.requesters.session_stats_requester.BaseAccountStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomAccountStats — INHERITS → skeletons.gui.shared.utils.requesters.IRandomAccountStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomVehStats — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.RandomVehStats.wtr (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RandomVehStats — INHERITS → gui.shared.utils.requesters.session_stats_requester.BaseVehicleStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RandomVehStats — INHERITS → skeletons.gui.shared.utils.requesters.IRandomVehStats (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.RatioValue — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.RatioValue._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.RatioValue — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.RatioValue._make (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.RatioValue — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.RatioValue._replace (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.RatioValue — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.RatioValue.dealt (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RatioValue — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.RatioValue.ratio (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RatioValue — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.RatioValue.received (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.RatioValue — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._SessionStatsRequester__getStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._SessionStatsRequester__getWtr (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getAccountStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getAccountWtr (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getStatsVehList (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester.getVehiclesStats (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.SessionStatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.ISessionStatsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._make (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta — DECLARES_METHOD → gui.shared.utils.requesters.session_stats_requester.ValueWithDelta._replace (Runtime class dictionary)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.ValueWithDelta.delta (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta — DECLARES_PROPERTY → gui.shared.utils.requesters.session_stats_requester.ValueWithDelta.value (Runtime property descriptor)
- gui.shared.utils.requesters.session_stats_requester.ValueWithDelta — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester._StatKind — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.session_stats_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.session_stats_requester — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:41Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 116 relationships.
