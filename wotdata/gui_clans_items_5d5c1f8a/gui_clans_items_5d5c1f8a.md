# gui.clans.items runtime API

- Module: gui.clans.items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:45Z
- Symbols: 522
- Resources: 0

## Runtime symbols

### gui.clans.items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "AccountClanData", 
    "AccountClanRatingsData", 
    "Building", 
    "BuildingStats", 
    "CLAN_INVITE_STATES", 
    "CLAN_INVITE_STATES_SORT_RULES", 
    "ClanADInviteData", 
    "ClanCommonData", 
    "ClanCreateInviteData", 
    "ClanExtInfoData", 
    "ClanFavouriteAttrs", 
    "ClanGlobalMapStatsData", 
    "ClanInviteData", 
    "ClanInviteWrapper", 
    "ClanMemberData", 
    "ClanPersonalInviteWrapper", 
    "ClanProvinceData", 
    "ClanRatingsData", 
    "ClanSearchData", 
    "ClanStrongholdInfoData", 
    "DefClanStrongholdInfoData", 
    "FieldsCheckerMixin", 
    "GlobalMapFrontInfoData", 
    "HofAttrs", 
    "LOG_WARNING", 
    "MAX_CLAN_MEMBERS_COUNT", 
    "ONE_DAY", 
    "StrongholdStatisticsData", 
    "_AccountClanData", 
    "_AccountClanRatingsData", 
    "_ClanADInviteData", 
    "_ClanCreateInviteData", 
    "_ClanExtInfoData", 
    "_ClanExtInfoDataCritical", 
    "_ClanFavouriteAttrs", 
    "_ClanGlobalMapStatsData", 
    "_ClanInviteData", 
    "_ClanMemberData", 
    "_ClanProvinceData", 
    "_ClanRatingsData", 
    "_ClanRatingsDataCriticalFields", 
    "_ClanSearchData", 
    "_ClanSearchDataCriticalFields", 
    "_ClanStrongholdInfoData", 
    "_GlobalMapFrontInfoData", 
    "_HofAttrs", 
    "_StrongholdStatisticsData", 
    "_defDateTime", 
    "backport", 
    "clans_fmts", 
    "conditionFormatter", 
    "datetime", 
    "fmtDelegat", 
    "fmtUnavailableValue", 
    "fmtZeroDivisionValue", 
    "formatString", 
    "g_preDefinedHosts", 
    "getEfficiency", 
    "getTimeDeltaTillNow", 
    "getTimestamp", 
    "int2roman", 
    "isValueAvailable", 
    "makeTupleByDict", 
    "namedtuple", 
    "passCensor", 
    "simpleFormatter", 
    "time_utils", 
    "toPercents"
  ]
}

### gui.clans.items.AccountClanData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getClanCooldownTill", 
    "getDbID"
  ], 
  "bases": [
    "gui.clans.items._AccountClanData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.AccountClanData.getClanCooldownTill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.AccountClanData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.AccountClanData.getDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.AccountClanData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.AccountClanRatingsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getAccountDbID", 
    "getBattleXpAvg", 
    "getBattlesCount", 
    "getBattlesPerformanceAvg", 
    "getGlobalRating", 
    "getXp"
  ], 
  "bases": [
    "gui.clans.items._AccountClanRatingsData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.AccountClanRatingsData.getAccountDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.AccountClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.AccountClanRatingsData.getBattleXpAvg

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.AccountClanRatingsData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.AccountClanRatingsData.getBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.AccountClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.AccountClanRatingsData.getBattlesPerformanceAvg

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.AccountClanRatingsData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.AccountClanRatingsData.getGlobalRating

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.AccountClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.AccountClanRatingsData.getXp

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.AccountClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.Building

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Building(type, direction, level, position)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "level", 
    "position", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items.Building._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.Building", 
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

### gui.clans.items.Building._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Building object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items.Building", 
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

### gui.clans.items.Building._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Building object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items.Building", 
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

### gui.clans.items.Building.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.Building"
}

### gui.clans.items.Building.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.Building"
}

### gui.clans.items.Building.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.Building"
}

### gui.clans.items.Building.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.Building"
}

### gui.clans.items.BuildingStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BuildingStats(position, type, level, hp, storage)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hp", 
    "level", 
    "position", 
    "storage", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items.BuildingStats._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.BuildingStats", 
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

### gui.clans.items.BuildingStats._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BuildingStats object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items.BuildingStats", 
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

### gui.clans.items.BuildingStats._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BuildingStats object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items.BuildingStats", 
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

### gui.clans.items.BuildingStats.hp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.BuildingStats"
}

### gui.clans.items.BuildingStats.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.BuildingStats"
}

### gui.clans.items.BuildingStats.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.BuildingStats"
}

### gui.clans.items.BuildingStats.storage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.BuildingStats"
}

### gui.clans.items.BuildingStats.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.BuildingStats"
}

### gui.clans.items.CLAN_INVITE_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED", 
    "DECLINED_RESENT", 
    "DELETED", 
    "ERROR", 
    "EXPIRED", 
    "EXPIRED_RESENT", 
    "PROCESSED", 
    "isActive"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.items.CLAN_INVITE_STATES.isActive

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.CLAN_INVITE_STATES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanADInviteData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAccountDbID", 
    "getClanDbID", 
    "getDbID", 
    "getTransactionID"
  ], 
  "bases": [
    "gui.clans.items._ClanADInviteData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanADInviteData.getAccountDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanADInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanADInviteData.getClanDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanADInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanADInviteData.getDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanADInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanADInviteData.getTransactionID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanADInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "fromClanPersonalInviteWrapper", 
    "fromClanSearchData", 
    "getAbbrev", 
    "getAvgExp", 
    "getBattlesCount", 
    "getDbID", 
    "getFullName", 
    "getLeaderDbID", 
    "getMotto", 
    "getName", 
    "getRating", 
    "getWinsRatio", 
    "isActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.items.ClanCommonData.fromClanPersonalInviteWrapper

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanCommonData.fromClanSearchData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanCommonData.getAbbrev

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.getAvgExp

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.getBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.getDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanCommonData.getFullName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.getLeaderDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.getMotto

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.getName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.getRating

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.getWinsRatio

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCommonData.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCommonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanCreateInviteData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountDbID", 
    "getClanDbID", 
    "getDbID"
  ], 
  "bases": [
    "gui.clans.items._ClanCreateInviteData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanCreateInviteData.getAccountDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCreateInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCreateInviteData.getClanDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCreateInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanCreateInviteData.getDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanCreateInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getCriticalFields", 
    "getClanName", 
    "getCreatedAt", 
    "getDbID", 
    "getFreePlaces", 
    "getFullName", 
    "getLeaderDbID", 
    "getMembersCount", 
    "getMotto", 
    "getTag", 
    "getTreasuryValue", 
    "hasFreePlaces", 
    "isOpened"
  ], 
  "bases": [
    "gui.clans.items.ClanExtInfoData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanExtInfoData._getCriticalFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanExtInfoData.getClanName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.getCreatedAt

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.getDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanExtInfoData.getFreePlaces

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.getFullName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.getLeaderDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.getMembersCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.getMotto

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.getTag

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.getTreasuryValue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanExtInfoData.hasFreePlaces

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanExtInfoData.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanExtInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanFavouriteAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getFavoritePrimetime", 
    "getFavouriteArena10", 
    "getFavouriteArena6", 
    "getFavouriteArena8"
  ], 
  "bases": [
    "gui.clans.items._ClanFavouriteAttrs", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanFavouriteAttrs.getFavoritePrimetime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanFavouriteAttrs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanFavouriteAttrs.getFavouriteArena10

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanFavouriteAttrs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanFavouriteAttrs.getFavouriteArena6

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanFavouriteAttrs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanFavouriteAttrs.getFavouriteArena8

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanFavouriteAttrs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getBattles10LevelCount", 
    "getBattles6LevelCount", 
    "getBattles8LevelCount", 
    "getBattlesCount", 
    "getCapturedProvincesCount", 
    "getCurrentProvincesCount", 
    "getInfluencePointsCount", 
    "getLoosesCount", 
    "getWins10LevelCount", 
    "getWins10LevelEfficiency", 
    "getWins6LevelCount", 
    "getWins6LevelEfficiency", 
    "getWins8LevelCount", 
    "getWins8LevelEfficiency", 
    "getWinsCount", 
    "getWinsEfficiency", 
    "hasGlobalMap"
  ], 
  "bases": [
    "gui.clans.items.ClanGlobalMapStatsData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanGlobalMapStatsData.getBattles10LevelCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getBattles6LevelCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getBattles8LevelCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getCapturedProvincesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getCurrentProvincesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getInfluencePointsCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getLoosesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getWins10LevelCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getWins10LevelEfficiency

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getWins6LevelCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getWins6LevelEfficiency

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getWins8LevelCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getWins8LevelEfficiency

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getWinsCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.getWinsEfficiency

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanGlobalMapStatsData.hasGlobalMap

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanGlobalMapStatsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "fromClanApplicationItem", 
    "fromClanCreateInviteData", 
    "fromClanInviteItem", 
    "getAccountDbID", 
    "getChangedBy", 
    "getChangerDbID", 
    "getClanDbID", 
    "getComment", 
    "getCreatedAt", 
    "getDbID", 
    "getSenderDbID", 
    "getStatus", 
    "getUpdatedAt", 
    "isActive"
  ], 
  "bases": [
    "gui.clans.items._ClanInviteData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanInviteData.fromClanApplicationItem

- Kind: method
- Signature: (cls, data, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteData.fromClanCreateInviteData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteData.fromClanInviteItem

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteData.getAccountDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getChangedBy

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getChangerDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getClanDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getComment

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getCreatedAt

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getSenderDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getStatus

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.getUpdatedAt

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteData.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "account", 
    "awgExp", 
    "battlesCount", 
    "createdAt", 
    "getAccountDbID", 
    "getAccountName", 
    "getBattleXpAvg", 
    "getBattlesCount", 
    "getBattlesPerformanceAvg", 
    "getChangedBy", 
    "getChangerDbID", 
    "getChangerName", 
    "getClanDbID", 
    "getComment", 
    "getCreatedAt", 
    "getDbID", 
    "getPersonalRating", 
    "getSenderDbID", 
    "getSenderName", 
    "getStatus", 
    "getStatusCode", 
    "getUpdatedAt", 
    "invite", 
    "message", 
    "personalRating", 
    "sender", 
    "sent", 
    "setChangerName", 
    "setInvite", 
    "setSender", 
    "setSenderName", 
    "setStatusCode", 
    "setUserName", 
    "status", 
    "updatedAt", 
    "userName", 
    "wins"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.items.ClanInviteWrapper.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.awgExp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.createdAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.getAccountDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getAccountName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getBattleXpAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getBattlesPerformanceAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getChangedBy

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getChangerDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getChangerName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getClanDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getComment

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getCreatedAt

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper.getPersonalRating

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getSenderDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getSenderName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getStatus

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.getStatusCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper.getUpdatedAt

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanInviteWrapper.invite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.personalRating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.sender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.sent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.setChangerName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper.setInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper.setSender

- Kind: method
- Signature: (self, sender)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sender"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper.setSenderName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper.setStatusCode

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper.setUserName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanInviteWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanInviteWrapper.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.updatedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanInviteWrapper.wins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanInviteWrapper"
}

### gui.clans.items.ClanMemberData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "getBattleXpAvg", 
    "getBattlesCount", 
    "getBattlesPerformanceAvg", 
    "getClanDbID", 
    "getDaysInClan", 
    "getDbID", 
    "getGlobalRating", 
    "getJoiningTime", 
    "getRole", 
    "getRoleIcon", 
    "getRoleString", 
    "getXp"
  ], 
  "bases": [
    "gui.clans.items._ClanMemberData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanMemberData.getBattleXpAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getBattlesPerformanceAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanMemberData.getDaysInClan

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getGlobalRating

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getJoiningTime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getRole

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getRoleIcon

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getRoleString

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanMemberData.getXp

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanMemberData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "awgExp", 
    "battlesCount", 
    "clanInfo", 
    "clanName", 
    "clanRatings", 
    "createdAt", 
    "getBattleXpAvg", 
    "getBattlesCount", 
    "getBattlesPerformanceAvg", 
    "getChangedBy", 
    "getChangerDbID", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanFullName", 
    "getClanMotto", 
    "getClanName", 
    "getComment", 
    "getCreatedAt", 
    "getDbID", 
    "getLeaderDbID", 
    "getPersonalRating", 
    "getSenderName", 
    "getStatus", 
    "getUpdatedAt", 
    "invite", 
    "isClanActive", 
    "message", 
    "personalRating", 
    "sent", 
    "setInvite", 
    "setSenderName", 
    "status", 
    "updatedAt", 
    "wins"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.items.ClanPersonalInviteWrapper.awgExp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.clanName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.clanRatings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.createdAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.getBattleXpAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getBattlesPerformanceAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getChangedBy

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getChangerDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getClanAbbrev

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getClanFullName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getClanMotto

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getClanName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getComment

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getCreatedAt

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getLeaderDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getPersonalRating

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getSenderName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getStatus

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.getUpdatedAt

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.invite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.isClanActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.personalRating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.sent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.setInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.setSenderName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanPersonalInviteWrapper.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.updatedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanPersonalInviteWrapper.wins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items.ClanPersonalInviteWrapper"
}

### gui.clans.items.ClanProvinceData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getArenaId", 
    "getArenaName", 
    "getFrontLevel", 
    "getFrontLocalizedName", 
    "getPeripheryID", 
    "getPeripheryName", 
    "getPillageCooldown", 
    "getPillageEndDatetime", 
    "getPrimeTime", 
    "getProvinceLocalizedName", 
    "getRevenue", 
    "getTurnsOwned", 
    "getUserPrimeTime", 
    "isHqConnected"
  ], 
  "bases": [
    "gui.clans.items._ClanProvinceData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanProvinceData.getArenaId

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getArenaName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getFrontLevel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getFrontLocalizedName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getPeripheryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanProvinceData.getPeripheryName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getPillageCooldown

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getPillageEndDatetime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanProvinceData.getProvinceLocalizedName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getRevenue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getTurnsOwned

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.getUserPrimeTime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanProvinceData.isHqConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanProvinceData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanRatingsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_getCriticalFields", 
    "getBattlesCountAvg", 
    "getBattlesPerformanceAvg", 
    "getClanDbID", 
    "getEfficiency", 
    "getEloRating10", 
    "getEloRating8", 
    "getGlobalMapBattlesFor28Days", 
    "getGlobalMapEloRating10", 
    "getGlobalMapEloRating6", 
    "getGlobalMapEloRating8", 
    "getGlobalMapEloRatingRank10", 
    "getGlobalMapEloRatingRank6", 
    "getGlobalMapEloRatingRank8", 
    "getWinsRatioAvg", 
    "hasFortRating", 
    "isActive", 
    "isBattlesOutdated", 
    "isGlobalMapOutdated", 
    "isSortiesOutdated"
  ], 
  "bases": [
    "gui.clans.items.ClanRatingsData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanRatingsData._getCriticalFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanRatingsData.getBattlesCountAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getBattlesPerformanceAvg

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanRatingsData.getEfficiency

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getEloRating10

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getEloRating8

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getGlobalMapBattlesFor28Days

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getGlobalMapEloRating10

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getGlobalMapEloRating6

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getGlobalMapEloRating8

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank10

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank6

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank8

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.getWinsRatioAvg

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanRatingsData.hasFortRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanRatingsData.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanRatingsData.isBattlesOutdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanRatingsData.isGlobalMapOutdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanRatingsData.isSortiesOutdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanRatingsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanSearchData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getCriticalFields", 
    "canAcceptsJoinRequests", 
    "getBattleXpAvg", 
    "getBattlesCount", 
    "getBattlesPerformanceAvg", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanFullName", 
    "getClanMotto", 
    "getClanName", 
    "getCreationDate", 
    "getLeaderDbID", 
    "getMembersCount", 
    "getPersonalRating", 
    "isClanActive", 
    "isValid"
  ], 
  "bases": [
    "gui.clans.items._ClanSearchData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanSearchData._getCriticalFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanSearchData.canAcceptsJoinRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanSearchData.getBattleXpAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getBattlesPerformanceAvg

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getClanAbbrev

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanSearchData.getClanFullName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getClanMotto

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getClanName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getCreationDate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getLeaderDbID

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getMembersCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.getPersonalRating

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanSearchData.isClanActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanSearchData.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanSearchData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanStrongholdInfoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "getAttacksCount", 
    "getBuildings", 
    "getDefenceBattlesCount", 
    "getDefenceCapturedEnemyBuildingsCount", 
    "getDefenceCapturedResourcesCount", 
    "getDefenceCombatsCount", 
    "getDefenceEnemyBaseCapturesPointsCount", 
    "getDefenceHour", 
    "getDefenceLostOwnBuildingsCount", 
    "getDefenceLostResourcesCount", 
    "getDefencesCount", 
    "getFbBattlesCount10", 
    "getFbBattlesCount8", 
    "getLevel", 
    "getSortieAbsoluteBattlesCount", 
    "getSortieAbsoluteResourcesCount", 
    "getSortieBattlesCount", 
    "getSortieChampionBattlesCount", 
    "getSortieChampionResourcesCount", 
    "getSortieLossesCount", 
    "getSortieMiddleBattlesCount", 
    "getSortieMiddleResourcesCount", 
    "getSortieWinsCount", 
    "getSuccessAttacksCount", 
    "getSuccessDefencesCount", 
    "hasFort", 
    "isDefenceModeActivated"
  ], 
  "bases": [
    "gui.clans.items.ClanStrongholdData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.ClanStrongholdInfoData.getAttacksCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getBuildings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefenceBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefenceCapturedEnemyBuildingsCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefenceCapturedResourcesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefenceCombatsCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefenceEnemyBaseCapturesPointsCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefenceHour

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefenceLostOwnBuildingsCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefenceLostResourcesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getDefencesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getFbBattlesCount10

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getFbBattlesCount8

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getLevel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieAbsoluteBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieAbsoluteResourcesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieChampionBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieChampionResourcesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieLossesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieMiddleBattlesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieMiddleResourcesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSortieWinsCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSuccessAttacksCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.getSuccessDefencesCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.ClanStrongholdInfoData.hasFort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.ClanStrongholdInfoData.isDefenceModeActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.ClanStrongholdInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.DefClanStrongholdInfoData

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    {
      "name": "buildings", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "defence_attack_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_success_attack_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_capture_enemy_building_total_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_combat_wins", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_defence_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_success_defence_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_enemy_base_capture_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_loss_own_building_total_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_resource_capture_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_resource_loss_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_absolute_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_champion_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_fort_resource_in_middle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_fort_resource_in_champion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_fort_resource_in_absolute", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_middle_battles_count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_wins", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "sortie_losses", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "total_resource_amount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_defence_efficiency", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_attack_efficiency", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "fb_battles_count_8", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "fb_battles_count_10", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "defence_mode_is_activated", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "defence_hour", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.clans.items.ClanStrongholdData"
}

### gui.clans.items.FieldsCheckerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCriticalFields", 
    "isFieldValid", 
    "isValid", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.items.FieldsCheckerMixin._getCriticalFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.FieldsCheckerMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.FieldsCheckerMixin.isFieldValid

- Kind: method
- Signature: (self, fieldName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.FieldsCheckerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fieldName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.FieldsCheckerMixin.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.FieldsCheckerMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.FieldsCheckerMixin.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.FieldsCheckerMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.GlobalMapFrontInfoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getFrontName", 
    "getMaxVehicleLevel", 
    "getMinVehicleLevel"
  ], 
  "bases": [
    "gui.clans.items._GlobalMapFrontInfoData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.GlobalMapFrontInfoData.getFrontName

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.GlobalMapFrontInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.GlobalMapFrontInfoData.getMaxVehicleLevel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.GlobalMapFrontInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.GlobalMapFrontInfoData.getMinVehicleLevel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.GlobalMapFrontInfoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.HofAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getErrors", 
    "getStatus"
  ], 
  "bases": [
    "gui.clans.items._HofAttrs", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.HofAttrs.getErrors

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.HofAttrs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.HofAttrs.getStatus

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.HofAttrs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.items.MAX_CLAN_MEMBERS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.clans.items.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.clans.items.StrongholdStatisticsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getElo10", 
    "getElo6", 
    "getElo8", 
    "getFortBattlesIn28Days", 
    "getLeagues", 
    "getSortiesIn28Days", 
    "getStrongholdLevel", 
    "hasFortBattles", 
    "hasSorties"
  ], 
  "bases": [
    "gui.clans.items.ClanStrongholdData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

### gui.clans.items.StrongholdStatisticsData.getElo10

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.StrongholdStatisticsData.getElo6

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.StrongholdStatisticsData.getElo8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.StrongholdStatisticsData.getFortBattlesIn28Days

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.StrongholdStatisticsData.getLeagues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.StrongholdStatisticsData.getSortiesIn28Days

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.StrongholdStatisticsData.getStrongholdLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.StrongholdStatisticsData.hasFortBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.StrongholdStatisticsData.hasSorties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items.StrongholdStatisticsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/items.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items._AccountClanData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AccountClanData(account_id, joined_at, clan_id, role_bw_flag, role_name, in_clan_cooldown_till)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "in_clan_cooldown_till", 
    "joined_at", 
    "role_bw_flag", 
    "role_name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._AccountClanData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._AccountClanData", 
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

### gui.clans.items._AccountClanData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AccountClanData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._AccountClanData", 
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

### gui.clans.items._AccountClanData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AccountClanData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._AccountClanData", 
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

### gui.clans.items._AccountClanData.account_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanData"
}

### gui.clans.items._AccountClanData.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanData"
}

### gui.clans.items._AccountClanData.in_clan_cooldown_till

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanData"
}

### gui.clans.items._AccountClanData.joined_at

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanData"
}

### gui.clans.items._AccountClanData.role_bw_flag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanData"
}

### gui.clans.items._AccountClanData.role_name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanData"
}

### gui.clans.items._AccountClanRatingsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AccountClanRatingsData(account_id, global_rating, battle_avg_xp, battles_count, battle_avg_performance, xp_amount)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "battle_avg_performance", 
    "battle_avg_xp", 
    "battles_count", 
    "global_rating", 
    "xp_amount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._AccountClanRatingsData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._AccountClanRatingsData", 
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

### gui.clans.items._AccountClanRatingsData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AccountClanRatingsData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._AccountClanRatingsData", 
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

### gui.clans.items._AccountClanRatingsData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AccountClanRatingsData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._AccountClanRatingsData", 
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

### gui.clans.items._AccountClanRatingsData.account_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

### gui.clans.items._AccountClanRatingsData.battle_avg_performance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

### gui.clans.items._AccountClanRatingsData.battle_avg_xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

### gui.clans.items._AccountClanRatingsData.battles_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

### gui.clans.items._AccountClanRatingsData.global_rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

### gui.clans.items._AccountClanRatingsData.xp_amount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._AccountClanRatingsData"
}

### gui.clans.items._ClanADInviteData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClanADInviteData(id, transaction_id, clan_id, account_id)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "id", 
    "transaction_id"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanADInviteData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanADInviteData", 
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

### gui.clans.items._ClanADInviteData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClanADInviteData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanADInviteData", 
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

### gui.clans.items._ClanADInviteData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClanADInviteData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanADInviteData", 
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

### gui.clans.items._ClanADInviteData.account_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanADInviteData"
}

### gui.clans.items._ClanADInviteData.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanADInviteData"
}

### gui.clans.items._ClanADInviteData.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanADInviteData"
}

### gui.clans.items._ClanADInviteData.transaction_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanADInviteData"
}

### gui.clans.items._ClanCreateInviteData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClanCreateInviteData(clan_id, id, account_id)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "id"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanCreateInviteData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanCreateInviteData", 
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

### gui.clans.items._ClanCreateInviteData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClanCreateInviteData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanCreateInviteData", 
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

### gui.clans.items._ClanCreateInviteData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClanCreateInviteData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanCreateInviteData", 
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

### gui.clans.items._ClanCreateInviteData.account_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

### gui.clans.items._ClanCreateInviteData.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

### gui.clans.items._ClanCreateInviteData.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanCreateInviteData"
}

### gui.clans.items._ClanExtInfoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ClanExtInfoData(name, tag, motto, members_count, created_at, leader_id, treasury, accepts_join_requests, clan_id)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accepts_join_requests", 
    "clan_id", 
    "created_at", 
    "leader_id", 
    "members_count", 
    "motto", 
    "name", 
    "tag", 
    "treasury"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanExtInfoData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanExtInfoData", 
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

### gui.clans.items._ClanExtInfoData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ClanExtInfoData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanExtInfoData", 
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

### gui.clans.items._ClanExtInfoData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ClanExtInfoData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanExtInfoData", 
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

### gui.clans.items._ClanExtInfoData.accepts_join_requests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanExtInfoData.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanExtInfoData.created_at

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanExtInfoData.leader_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanExtInfoData.members_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanExtInfoData.motto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanExtInfoData.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanExtInfoData.tag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanExtInfoData.treasury

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanExtInfoData"
}

### gui.clans.items._ClanFavouriteAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClanFavouriteAttrs(clan_id, favorite_arena_6, favorite_arena_8, favorite_arena_10, favorite_primetime, favorite_arenas)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clan_id", 
    "favorite_arena_10", 
    "favorite_arena_6", 
    "favorite_arena_8", 
    "favorite_arenas", 
    "favorite_primetime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanFavouriteAttrs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanFavouriteAttrs", 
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

### gui.clans.items._ClanFavouriteAttrs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClanFavouriteAttrs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanFavouriteAttrs", 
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

### gui.clans.items._ClanFavouriteAttrs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClanFavouriteAttrs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanFavouriteAttrs", 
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

### gui.clans.items._ClanFavouriteAttrs.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

### gui.clans.items._ClanFavouriteAttrs.favorite_arena_10

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

### gui.clans.items._ClanFavouriteAttrs.favorite_arena_6

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

### gui.clans.items._ClanFavouriteAttrs.favorite_arena_8

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

### gui.clans.items._ClanFavouriteAttrs.favorite_arenas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

### gui.clans.items._ClanFavouriteAttrs.favorite_primetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanFavouriteAttrs"
}

### gui.clans.items._ClanGlobalMapStatsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ClanGlobalMapStatsData(battles_lost, influence_points, provinces_captured, battles_played, battles_won, battles_played_on_6_level, battles_won_on_6_level, battles_played_on_8_level, battles_won_on_8_level, battles_played_on_10_level, battles_won_on_10_level, provinces_count)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battles_lost", 
    "battles_played", 
    "battles_played_on_10_level", 
    "battles_played_on_6_level", 
    "battles_played_on_8_level", 
    "battles_won", 
    "battles_won_on_10_level", 
    "battles_won_on_6_level", 
    "battles_won_on_8_level", 
    "influence_points", 
    "provinces_captured", 
    "provinces_count"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanGlobalMapStatsData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData", 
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

### gui.clans.items._ClanGlobalMapStatsData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ClanGlobalMapStatsData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData", 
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

### gui.clans.items._ClanGlobalMapStatsData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ClanGlobalMapStatsData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData", 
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

### gui.clans.items._ClanGlobalMapStatsData.battles_lost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.battles_played

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.battles_played_on_10_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.battles_played_on_6_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.battles_played_on_8_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.battles_won

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.battles_won_on_10_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.battles_won_on_6_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.battles_won_on_8_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.influence_points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.provinces_captured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanGlobalMapStatsData.provinces_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanGlobalMapStatsData"
}

### gui.clans.items._ClanInviteData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClanInviteData(account_id, clan_id, comment, created_at, id, sender_id, status, updated_at, status_changer_id)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "comment", 
    "created_at", 
    "id", 
    "sender_id", 
    "status", 
    "status_changer_id", 
    "updated_at"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanInviteData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanInviteData", 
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

### gui.clans.items._ClanInviteData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClanInviteData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanInviteData", 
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

### gui.clans.items._ClanInviteData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClanInviteData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanInviteData", 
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

### gui.clans.items._ClanInviteData.account_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanInviteData.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanInviteData.comment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanInviteData.created_at

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanInviteData.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanInviteData.sender_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanInviteData.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanInviteData.status_changer_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanInviteData.updated_at

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanInviteData"
}

### gui.clans.items._ClanMemberData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClanMemberData(account_id, role_bw_flag, clan_id, joined_at, ratings)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "account_id", 
    "clan_id", 
    "joined_at", 
    "ratings", 
    "role_bw_flag"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanMemberData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanMemberData", 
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

### gui.clans.items._ClanMemberData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClanMemberData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanMemberData", 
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

### gui.clans.items._ClanMemberData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClanMemberData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanMemberData", 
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

### gui.clans.items._ClanMemberData.account_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

### gui.clans.items._ClanMemberData.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

### gui.clans.items._ClanMemberData.joined_at

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

### gui.clans.items._ClanMemberData.ratings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

### gui.clans.items._ClanMemberData.role_bw_flag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanMemberData"
}

### gui.clans.items._ClanProvinceData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClanProvinceData(front_name, province_id, revenue, hq_connected, prime_time, periphery, game_map, turns_owned, province_id_localized, front_name_localized, frontInfo, pillage_cooldown, pillage_end_datetime, arena_id)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arena_id", 
    "frontInfo", 
    "front_name", 
    "front_name_localized", 
    "game_map", 
    "hq_connected", 
    "periphery", 
    "pillage_cooldown", 
    "pillage_end_datetime", 
    "prime_time", 
    "province_id", 
    "province_id_localized", 
    "revenue", 
    "turns_owned"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanProvinceData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanProvinceData", 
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

### gui.clans.items._ClanProvinceData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClanProvinceData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanProvinceData", 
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

### gui.clans.items._ClanProvinceData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClanProvinceData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanProvinceData", 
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

### gui.clans.items._ClanProvinceData.arena_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.frontInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.front_name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.front_name_localized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.game_map

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.hq_connected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.periphery

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.pillage_cooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.pillage_end_datetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.prime_time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.province_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.province_id_localized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.revenue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanProvinceData.turns_owned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanProvinceData"
}

### gui.clans.items._ClanRatingsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ClanRatingsData(clan_id, efficiency, battles_count_avg, wins_ratio_avg, xp_avg, gm_elo_rating_6, gm_elo_rating_8, gm_elo_rating_10, gm_elo_rating_6_rank, gm_elo_rating_8_rank, gm_elo_rating_10_rank, fb_elo_rating_8, fb_elo_rating_10, fb_battles_count_10_28d, fs_battles_count_10_28d, gm_battles_count_28d, fs_battles_count_28d, fb_battles_count_28d)

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battles_count_avg", 
    "clan_id", 
    "efficiency", 
    "fb_battles_count_10_28d", 
    "fb_battles_count_28d", 
    "fb_elo_rating_10", 
    "fb_elo_rating_8", 
    "fs_battles_count_10_28d", 
    "fs_battles_count_28d", 
    "gm_battles_count_28d", 
    "gm_elo_rating_10", 
    "gm_elo_rating_10_rank", 
    "gm_elo_rating_6", 
    "gm_elo_rating_6_rank", 
    "gm_elo_rating_8", 
    "gm_elo_rating_8_rank", 
    "wins_ratio_avg", 
    "xp_avg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanRatingsData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanRatingsData", 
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

### gui.clans.items._ClanRatingsData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ClanRatingsData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanRatingsData", 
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

### gui.clans.items._ClanRatingsData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ClanRatingsData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanRatingsData", 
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

### gui.clans.items._ClanRatingsData.battles_count_avg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.efficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.fb_battles_count_10_28d

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.fb_battles_count_28d

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 17

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.fb_elo_rating_10

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.fb_elo_rating_8

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.fs_battles_count_10_28d

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 14

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.fs_battles_count_28d

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 16

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.gm_battles_count_28d

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 15

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.gm_elo_rating_10

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.gm_elo_rating_10_rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.gm_elo_rating_6

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.gm_elo_rating_6_rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.gm_elo_rating_8

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.gm_elo_rating_8_rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.wins_ratio_avg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanRatingsData.xp_avg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanRatingsData"
}

### gui.clans.items._ClanSearchData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClanSearchData(name, tag, motto, clan_id, leader_id, members_count, created_at, accepts_join_requests, treasury, clan_ratings_data)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accepts_join_requests", 
    "clan_id", 
    "clan_ratings_data", 
    "created_at", 
    "leader_id", 
    "members_count", 
    "motto", 
    "name", 
    "tag", 
    "treasury"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanSearchData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanSearchData", 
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

### gui.clans.items._ClanSearchData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClanSearchData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanSearchData", 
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

### gui.clans.items._ClanSearchData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClanSearchData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanSearchData", 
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

### gui.clans.items._ClanSearchData.accepts_join_requests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.clan_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.clan_ratings_data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.created_at

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.leader_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.members_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.motto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.tag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanSearchData.treasury

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanSearchData"
}

### gui.clans.items._ClanStrongholdInfoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ClanStrongholdData(buildings, defence_attack_count, defence_success_attack_count, defence_battles_count, defence_capture_enemy_building_total_count, defence_combat_wins, defence_defence_count, defence_success_defence_count, defence_enemy_base_capture_count, defence_loss_own_building_total_count, defence_resource_capture_count, defence_resource_loss_count, sortie_absolute_battles_count, sortie_battles_count, sortie_champion_battles_count, sortie_fort_resource_in_middle, sortie_fort_resource_in_champion, sortie_fort_resource_in_absolute, sortie_middle_battles_count, sortie_wins, sortie_losses, level, total_resource_amount, defence_defence_efficiency, defence_attack_efficiency, fb_battles_count_8, fb_battles_count_10, defence_mode_is_activated, defence_hour)

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "buildings", 
    "defence_attack_count", 
    "defence_attack_efficiency", 
    "defence_battles_count", 
    "defence_capture_enemy_building_total_count", 
    "defence_combat_wins", 
    "defence_defence_count", 
    "defence_defence_efficiency", 
    "defence_enemy_base_capture_count", 
    "defence_hour", 
    "defence_loss_own_building_total_count", 
    "defence_mode_is_activated", 
    "defence_resource_capture_count", 
    "defence_resource_loss_count", 
    "defence_success_attack_count", 
    "defence_success_defence_count", 
    "fb_battles_count_10", 
    "fb_battles_count_8", 
    "level", 
    "sortie_absolute_battles_count", 
    "sortie_battles_count", 
    "sortie_champion_battles_count", 
    "sortie_fort_resource_in_absolute", 
    "sortie_fort_resource_in_champion", 
    "sortie_fort_resource_in_middle", 
    "sortie_losses", 
    "sortie_middle_battles_count", 
    "sortie_wins", 
    "total_resource_amount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._ClanStrongholdInfoData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanStrongholdInfoData", 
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

### gui.clans.items._ClanStrongholdInfoData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ClanStrongholdData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanStrongholdInfoData", 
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

### gui.clans.items._ClanStrongholdInfoData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ClanStrongholdData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._ClanStrongholdInfoData", 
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

### gui.clans.items._ClanStrongholdInfoData.buildings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_attack_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_attack_efficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 24

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_battles_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_capture_enemy_building_total_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_combat_wins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_defence_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_defence_efficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 23

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_enemy_base_capture_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_hour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 28

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_loss_own_building_total_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_mode_is_activated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 27

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_resource_capture_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_resource_loss_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_success_attack_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.defence_success_defence_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.fb_battles_count_10

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 26

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.fb_battles_count_8

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 25

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 21

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_absolute_battles_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_battles_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_champion_battles_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 14

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_absolute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 17

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_champion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 16

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_middle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 15

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_losses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 20

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_middle_battles_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 18

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.sortie_wins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 19

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._ClanStrongholdInfoData.total_resource_amount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 22

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._ClanStrongholdInfoData"
}

### gui.clans.items._GlobalMapFrontInfoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_GlobalMapFrontInfoData(front_name, min_vehicle_level, max_vehicle_level)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "front_name", 
    "max_vehicle_level", 
    "min_vehicle_level"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._GlobalMapFrontInfoData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData", 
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

### gui.clans.items._GlobalMapFrontInfoData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _GlobalMapFrontInfoData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData", 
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

### gui.clans.items._GlobalMapFrontInfoData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _GlobalMapFrontInfoData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData", 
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

### gui.clans.items._GlobalMapFrontInfoData.front_name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

### gui.clans.items._GlobalMapFrontInfoData.max_vehicle_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

### gui.clans.items._GlobalMapFrontInfoData.min_vehicle_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._GlobalMapFrontInfoData"
}

### gui.clans.items._HofAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_HofAttrs(status, errors)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "errors", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._HofAttrs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._HofAttrs", 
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

### gui.clans.items._HofAttrs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _HofAttrs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._HofAttrs", 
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

### gui.clans.items._HofAttrs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _HofAttrs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._HofAttrs", 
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

### gui.clans.items._HofAttrs.errors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._HofAttrs"
}

### gui.clans.items._HofAttrs.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._HofAttrs"
}

### gui.clans.items._StrongholdStatisticsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ClanStrongholdData(elo_10, elo_8, elo_6, sorties_in_28_days, fort_battles_in_28_days, stronghold_level, leagues)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "elo_10", 
    "elo_6", 
    "elo_8", 
    "fort_battles_in_28_days", 
    "leagues", 
    "sorties_in_28_days", 
    "stronghold_level"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.items._StrongholdStatisticsData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.items._StrongholdStatisticsData", 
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

### gui.clans.items._StrongholdStatisticsData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ClanStrongholdData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.items._StrongholdStatisticsData", 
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

### gui.clans.items._StrongholdStatisticsData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ClanStrongholdData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.items._StrongholdStatisticsData", 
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

### gui.clans.items._StrongholdStatisticsData.elo_10

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

### gui.clans.items._StrongholdStatisticsData.elo_6

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

### gui.clans.items._StrongholdStatisticsData.elo_8

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

### gui.clans.items._StrongholdStatisticsData.fort_battles_in_28_days

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

### gui.clans.items._StrongholdStatisticsData.leagues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

### gui.clans.items._StrongholdStatisticsData.sorties_in_28_days

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

### gui.clans.items._StrongholdStatisticsData.stronghold_level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.items._StrongholdStatisticsData"
}

### gui.clans.items.conditionFormatter

- Kind: function
- Signature: (formatter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "formatter"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### gui.clans.items.fmtDelegat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "path", 
      "dummy"
    ], 
    "code_flags": 3, 
    "defaults": [
      "--"
    ], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.fmtUnavailableValue

- Kind: function
- Signature: (fields=(), dummy=--)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fields", 
      "dummy"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "--"
    ], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.fmtZeroDivisionValue

- Kind: function
- Signature: (defValue=0, dummy=--)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defValue", 
      "dummy"
    ], 
    "code_flags": 3, 
    "defaults": [
      "0", 
      "--"
    ], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.formatString

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### gui.clans.items.getEfficiency

- Kind: function
- Signature: (dividend, delimiter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dividend", 
      "delimiter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.getTimeDeltaTillNow

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.getTimestamp

- Kind: function
- Signature: (datetimeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "datetimeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.int2roman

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.isValueAvailable

- Kind: function
- Signature: (getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "getter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.makeTupleByDict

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

### gui.clans.items.namedtuple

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

### gui.clans.items.passCensor

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.simpleFormatter

- Kind: function
- Signature: (formatter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "formatter"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.items.toPercents

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 11, 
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

- gui.clans.items.AccountClanData — DECLARES_METHOD → gui.clans.items.AccountClanData.getClanCooldownTill (Runtime class dictionary)
- gui.clans.items.AccountClanData — DECLARES_METHOD → gui.clans.items.AccountClanData.getDbID (Runtime class dictionary)
- gui.clans.items.AccountClanData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.AccountClanData — INHERITS → gui.clans.items._AccountClanData (Runtime class __bases__)
- gui.clans.items.AccountClanRatingsData — DECLARES_METHOD → gui.clans.items.AccountClanRatingsData.getAccountDbID (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData — DECLARES_METHOD → gui.clans.items.AccountClanRatingsData.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData — DECLARES_METHOD → gui.clans.items.AccountClanRatingsData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData — DECLARES_METHOD → gui.clans.items.AccountClanRatingsData.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData — DECLARES_METHOD → gui.clans.items.AccountClanRatingsData.getGlobalRating (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData — DECLARES_METHOD → gui.clans.items.AccountClanRatingsData.getXp (Runtime class dictionary)
- gui.clans.items.AccountClanRatingsData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.AccountClanRatingsData — INHERITS → gui.clans.items._AccountClanRatingsData (Runtime class __bases__)
- gui.clans.items.BuildingStats — DECLARES_METHOD → gui.clans.items.BuildingStats._asdict (Runtime class dictionary)
- gui.clans.items.BuildingStats — DECLARES_METHOD → gui.clans.items.BuildingStats._make (Runtime class dictionary)
- gui.clans.items.BuildingStats — DECLARES_METHOD → gui.clans.items.BuildingStats._replace (Runtime class dictionary)
- gui.clans.items.BuildingStats — DECLARES_PROPERTY → gui.clans.items.BuildingStats.hp (Runtime property descriptor)
- gui.clans.items.BuildingStats — DECLARES_PROPERTY → gui.clans.items.BuildingStats.level (Runtime property descriptor)
- gui.clans.items.BuildingStats — DECLARES_PROPERTY → gui.clans.items.BuildingStats.position (Runtime property descriptor)
- gui.clans.items.BuildingStats — DECLARES_PROPERTY → gui.clans.items.BuildingStats.storage (Runtime property descriptor)
- gui.clans.items.BuildingStats — DECLARES_PROPERTY → gui.clans.items.BuildingStats.type (Runtime property descriptor)
- gui.clans.items.BuildingStats — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items.Building — DECLARES_METHOD → gui.clans.items.Building._asdict (Runtime class dictionary)
- gui.clans.items.Building — DECLARES_METHOD → gui.clans.items.Building._make (Runtime class dictionary)
- gui.clans.items.Building — DECLARES_METHOD → gui.clans.items.Building._replace (Runtime class dictionary)
- gui.clans.items.Building — DECLARES_PROPERTY → gui.clans.items.Building.direction (Runtime property descriptor)
- gui.clans.items.Building — DECLARES_PROPERTY → gui.clans.items.Building.level (Runtime property descriptor)
- gui.clans.items.Building — DECLARES_PROPERTY → gui.clans.items.Building.position (Runtime property descriptor)
- gui.clans.items.Building — DECLARES_PROPERTY → gui.clans.items.Building.type (Runtime property descriptor)
- gui.clans.items.Building — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items.CLAN_INVITE_STATES — DECLARES_METHOD → gui.clans.items.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.clans.items.CLAN_INVITE_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.items.ClanADInviteData — DECLARES_METHOD → gui.clans.items.ClanADInviteData.getAccountDbID (Runtime class dictionary)
- gui.clans.items.ClanADInviteData — DECLARES_METHOD → gui.clans.items.ClanADInviteData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanADInviteData — DECLARES_METHOD → gui.clans.items.ClanADInviteData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanADInviteData — DECLARES_METHOD → gui.clans.items.ClanADInviteData.getTransactionID (Runtime class dictionary)
- gui.clans.items.ClanADInviteData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanADInviteData — INHERITS → gui.clans.items._ClanADInviteData (Runtime class __bases__)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.fromClanPersonalInviteWrapper (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.fromClanSearchData (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getAbbrev (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getAvgExp (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getFullName (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getLeaderDbID (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getMotto (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getName (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getRating (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.getWinsRatio (Runtime class dictionary)
- gui.clans.items.ClanCommonData — DECLARES_METHOD → gui.clans.items.ClanCommonData.isActive (Runtime class dictionary)
- gui.clans.items.ClanCommonData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.items.ClanCreateInviteData — DECLARES_METHOD → gui.clans.items.ClanCreateInviteData.getAccountDbID (Runtime class dictionary)
- gui.clans.items.ClanCreateInviteData — DECLARES_METHOD → gui.clans.items.ClanCreateInviteData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanCreateInviteData — DECLARES_METHOD → gui.clans.items.ClanCreateInviteData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanCreateInviteData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanCreateInviteData — INHERITS → gui.clans.items._ClanCreateInviteData (Runtime class __bases__)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData._getCriticalFields (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getClanName (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getCreatedAt (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getFreePlaces (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getFullName (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getLeaderDbID (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getMembersCount (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getMotto (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getTag (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.getTreasuryValue (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.hasFreePlaces (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — DECLARES_METHOD → gui.clans.items.ClanExtInfoData.isOpened (Runtime class dictionary)
- gui.clans.items.ClanExtInfoData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanExtInfoData — INHERITS → gui.clans.items.ClanExtInfoData (Runtime class __bases__)
- gui.clans.items.ClanFavouriteAttrs — DECLARES_METHOD → gui.clans.items.ClanFavouriteAttrs.getFavoritePrimetime (Runtime class dictionary)
- gui.clans.items.ClanFavouriteAttrs — DECLARES_METHOD → gui.clans.items.ClanFavouriteAttrs.getFavouriteArena10 (Runtime class dictionary)
- gui.clans.items.ClanFavouriteAttrs — DECLARES_METHOD → gui.clans.items.ClanFavouriteAttrs.getFavouriteArena6 (Runtime class dictionary)
- gui.clans.items.ClanFavouriteAttrs — DECLARES_METHOD → gui.clans.items.ClanFavouriteAttrs.getFavouriteArena8 (Runtime class dictionary)
- gui.clans.items.ClanFavouriteAttrs — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanFavouriteAttrs — INHERITS → gui.clans.items._ClanFavouriteAttrs (Runtime class __bases__)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getBattles10LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getBattles6LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getBattles8LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getCapturedProvincesCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getCurrentProvincesCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getInfluencePointsCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getLoosesCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getWins10LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getWins10LevelEfficiency (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getWins6LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getWins6LevelEfficiency (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getWins8LevelCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getWins8LevelEfficiency (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getWinsCount (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.getWinsEfficiency (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items.ClanGlobalMapStatsData.hasGlobalMap (Runtime class dictionary)
- gui.clans.items.ClanGlobalMapStatsData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanGlobalMapStatsData — INHERITS → gui.clans.items.ClanGlobalMapStatsData (Runtime class __bases__)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.fromClanApplicationItem (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.fromClanCreateInviteData (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.fromClanInviteItem (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getAccountDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getChangedBy (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getChangerDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getComment (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getCreatedAt (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getSenderDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getStatus (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.getUpdatedAt (Runtime class dictionary)
- gui.clans.items.ClanInviteData — DECLARES_METHOD → gui.clans.items.ClanInviteData.isActive (Runtime class dictionary)
- gui.clans.items.ClanInviteData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanInviteData — INHERITS → gui.clans.items._ClanInviteData (Runtime class __bases__)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getAccountDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getAccountName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getChangedBy (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getChangerDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getChangerName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getComment (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getCreatedAt (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getPersonalRating (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getSenderDbID (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getSenderName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getStatus (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getStatusCode (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.getUpdatedAt (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.setChangerName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.setInvite (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.setSender (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.setSenderName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.setStatusCode (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanInviteWrapper.setUserName (Runtime class dictionary)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.account (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.awgExp (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.battlesCount (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.createdAt (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.invite (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.message (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.personalRating (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.sender (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.sent (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.status (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.updatedAt (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.userName (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanInviteWrapper.wins (Runtime property descriptor)
- gui.clans.items.ClanInviteWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getDaysInClan (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getDbID (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getGlobalRating (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getJoiningTime (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getRole (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getRoleIcon (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getRoleString (Runtime class dictionary)
- gui.clans.items.ClanMemberData — DECLARES_METHOD → gui.clans.items.ClanMemberData.getXp (Runtime class dictionary)
- gui.clans.items.ClanMemberData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanMemberData — INHERITS → gui.clans.items._ClanMemberData (Runtime class __bases__)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getChangedBy (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getChangerDbID (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getClanAbbrev (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getClanFullName (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getClanMotto (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getClanName (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getComment (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getCreatedAt (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getDbID (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getLeaderDbID (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getPersonalRating (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getSenderName (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getStatus (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.getUpdatedAt (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.isClanActive (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.setInvite (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_METHOD → gui.clans.items.ClanPersonalInviteWrapper.setSenderName (Runtime class dictionary)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.awgExp (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.battlesCount (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.clanInfo (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.clanName (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.clanRatings (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.createdAt (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.invite (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.message (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.personalRating (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.sent (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.status (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.updatedAt (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — DECLARES_PROPERTY → gui.clans.items.ClanPersonalInviteWrapper.wins (Runtime property descriptor)
- gui.clans.items.ClanPersonalInviteWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getArenaId (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getArenaName (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getFrontLevel (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getFrontLocalizedName (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getPeripheryID (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getPeripheryName (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getPillageCooldown (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getPillageEndDatetime (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getPrimeTime (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getProvinceLocalizedName (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getRevenue (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getTurnsOwned (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.getUserPrimeTime (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — DECLARES_METHOD → gui.clans.items.ClanProvinceData.isHqConnected (Runtime class dictionary)
- gui.clans.items.ClanProvinceData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanProvinceData — INHERITS → gui.clans.items._ClanProvinceData (Runtime class __bases__)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData._getCriticalFields (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getBattlesCountAvg (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getEfficiency (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getEloRating10 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getEloRating8 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getGlobalMapBattlesFor28Days (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getGlobalMapEloRating10 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getGlobalMapEloRating6 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getGlobalMapEloRating8 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank10 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank6 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getGlobalMapEloRatingRank8 (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.getWinsRatioAvg (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.hasFortRating (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.isActive (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.isBattlesOutdated (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.isGlobalMapOutdated (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — DECLARES_METHOD → gui.clans.items.ClanRatingsData.isSortiesOutdated (Runtime class dictionary)
- gui.clans.items.ClanRatingsData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanRatingsData — INHERITS → gui.clans.items.ClanRatingsData (Runtime class __bases__)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData._getCriticalFields (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.canAcceptsJoinRequests (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getBattleXpAvg (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getBattlesPerformanceAvg (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getClanAbbrev (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getClanDbID (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getClanFullName (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getClanMotto (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getClanName (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getCreationDate (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getLeaderDbID (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getMembersCount (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.getPersonalRating (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.isClanActive (Runtime class dictionary)
- gui.clans.items.ClanSearchData — DECLARES_METHOD → gui.clans.items.ClanSearchData.isValid (Runtime class dictionary)
- gui.clans.items.ClanSearchData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanSearchData — INHERITS → gui.clans.items._ClanSearchData (Runtime class __bases__)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getAttacksCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getBuildings (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefenceBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefenceCapturedEnemyBuildingsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefenceCapturedResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefenceCombatsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefenceEnemyBaseCapturesPointsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefenceHour (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefenceLostOwnBuildingsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefenceLostResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getDefencesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getFbBattlesCount10 (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getFbBattlesCount8 (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getLevel (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieAbsoluteBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieAbsoluteResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieChampionBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieChampionResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieLossesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieMiddleBattlesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieMiddleResourcesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSortieWinsCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSuccessAttacksCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.getSuccessDefencesCount (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.hasFort (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items.ClanStrongholdInfoData.isDefenceModeActivated (Runtime class dictionary)
- gui.clans.items.ClanStrongholdInfoData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.ClanStrongholdInfoData — INHERITS → gui.clans.items.ClanStrongholdData (Runtime class __bases__)
- gui.clans.items.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.items.FieldsCheckerMixin._getCriticalFields (Runtime class dictionary)
- gui.clans.items.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.items.FieldsCheckerMixin.isFieldValid (Runtime class dictionary)
- gui.clans.items.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.items.FieldsCheckerMixin.isValid (Runtime class dictionary)
- gui.clans.items.FieldsCheckerMixin — DECLARES_METHOD → gui.clans.items.FieldsCheckerMixin.update (Runtime class dictionary)
- gui.clans.items.FieldsCheckerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.items.GlobalMapFrontInfoData — DECLARES_METHOD → gui.clans.items.GlobalMapFrontInfoData.getFrontName (Runtime class dictionary)
- gui.clans.items.GlobalMapFrontInfoData — DECLARES_METHOD → gui.clans.items.GlobalMapFrontInfoData.getMaxVehicleLevel (Runtime class dictionary)
- gui.clans.items.GlobalMapFrontInfoData — DECLARES_METHOD → gui.clans.items.GlobalMapFrontInfoData.getMinVehicleLevel (Runtime class dictionary)
- gui.clans.items.GlobalMapFrontInfoData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.GlobalMapFrontInfoData — INHERITS → gui.clans.items._GlobalMapFrontInfoData (Runtime class __bases__)
- gui.clans.items.HofAttrs — DECLARES_METHOD → gui.clans.items.HofAttrs.getErrors (Runtime class dictionary)
- gui.clans.items.HofAttrs — DECLARES_METHOD → gui.clans.items.HofAttrs.getStatus (Runtime class dictionary)
- gui.clans.items.HofAttrs — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.HofAttrs — INHERITS → gui.clans.items._HofAttrs (Runtime class __bases__)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.getElo10 (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.getElo6 (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.getElo8 (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.getFortBattlesIn28Days (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.getLeagues (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.getSortiesIn28Days (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.getStrongholdLevel (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.hasFortBattles (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items.StrongholdStatisticsData.hasSorties (Runtime class dictionary)
- gui.clans.items.StrongholdStatisticsData — INHERITS → gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.clans.items.StrongholdStatisticsData — INHERITS → gui.clans.items.ClanStrongholdData (Runtime class __bases__)
- gui.clans.items._AccountClanData — DECLARES_METHOD → gui.clans.items._AccountClanData._asdict (Runtime class dictionary)
- gui.clans.items._AccountClanData — DECLARES_METHOD → gui.clans.items._AccountClanData._make (Runtime class dictionary)
- gui.clans.items._AccountClanData — DECLARES_METHOD → gui.clans.items._AccountClanData._replace (Runtime class dictionary)
- gui.clans.items._AccountClanData — DECLARES_PROPERTY → gui.clans.items._AccountClanData.account_id (Runtime property descriptor)
- gui.clans.items._AccountClanData — DECLARES_PROPERTY → gui.clans.items._AccountClanData.clan_id (Runtime property descriptor)
- gui.clans.items._AccountClanData — DECLARES_PROPERTY → gui.clans.items._AccountClanData.in_clan_cooldown_till (Runtime property descriptor)
- gui.clans.items._AccountClanData — DECLARES_PROPERTY → gui.clans.items._AccountClanData.joined_at (Runtime property descriptor)
- gui.clans.items._AccountClanData — DECLARES_PROPERTY → gui.clans.items._AccountClanData.role_bw_flag (Runtime property descriptor)
- gui.clans.items._AccountClanData — DECLARES_PROPERTY → gui.clans.items._AccountClanData.role_name (Runtime property descriptor)
- gui.clans.items._AccountClanData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._AccountClanRatingsData — DECLARES_METHOD → gui.clans.items._AccountClanRatingsData._asdict (Runtime class dictionary)
- gui.clans.items._AccountClanRatingsData — DECLARES_METHOD → gui.clans.items._AccountClanRatingsData._make (Runtime class dictionary)
- gui.clans.items._AccountClanRatingsData — DECLARES_METHOD → gui.clans.items._AccountClanRatingsData._replace (Runtime class dictionary)
- gui.clans.items._AccountClanRatingsData — DECLARES_PROPERTY → gui.clans.items._AccountClanRatingsData.account_id (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData — DECLARES_PROPERTY → gui.clans.items._AccountClanRatingsData.battle_avg_performance (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData — DECLARES_PROPERTY → gui.clans.items._AccountClanRatingsData.battle_avg_xp (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData — DECLARES_PROPERTY → gui.clans.items._AccountClanRatingsData.battles_count (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData — DECLARES_PROPERTY → gui.clans.items._AccountClanRatingsData.global_rating (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData — DECLARES_PROPERTY → gui.clans.items._AccountClanRatingsData.xp_amount (Runtime property descriptor)
- gui.clans.items._AccountClanRatingsData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanADInviteData — DECLARES_METHOD → gui.clans.items._ClanADInviteData._asdict (Runtime class dictionary)
- gui.clans.items._ClanADInviteData — DECLARES_METHOD → gui.clans.items._ClanADInviteData._make (Runtime class dictionary)
- gui.clans.items._ClanADInviteData — DECLARES_METHOD → gui.clans.items._ClanADInviteData._replace (Runtime class dictionary)
- gui.clans.items._ClanADInviteData — DECLARES_PROPERTY → gui.clans.items._ClanADInviteData.account_id (Runtime property descriptor)
- gui.clans.items._ClanADInviteData — DECLARES_PROPERTY → gui.clans.items._ClanADInviteData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanADInviteData — DECLARES_PROPERTY → gui.clans.items._ClanADInviteData.id (Runtime property descriptor)
- gui.clans.items._ClanADInviteData — DECLARES_PROPERTY → gui.clans.items._ClanADInviteData.transaction_id (Runtime property descriptor)
- gui.clans.items._ClanADInviteData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanCreateInviteData — DECLARES_METHOD → gui.clans.items._ClanCreateInviteData._asdict (Runtime class dictionary)
- gui.clans.items._ClanCreateInviteData — DECLARES_METHOD → gui.clans.items._ClanCreateInviteData._make (Runtime class dictionary)
- gui.clans.items._ClanCreateInviteData — DECLARES_METHOD → gui.clans.items._ClanCreateInviteData._replace (Runtime class dictionary)
- gui.clans.items._ClanCreateInviteData — DECLARES_PROPERTY → gui.clans.items._ClanCreateInviteData.account_id (Runtime property descriptor)
- gui.clans.items._ClanCreateInviteData — DECLARES_PROPERTY → gui.clans.items._ClanCreateInviteData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanCreateInviteData — DECLARES_PROPERTY → gui.clans.items._ClanCreateInviteData.id (Runtime property descriptor)
- gui.clans.items._ClanCreateInviteData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanExtInfoData — DECLARES_METHOD → gui.clans.items._ClanExtInfoData._asdict (Runtime class dictionary)
- gui.clans.items._ClanExtInfoData — DECLARES_METHOD → gui.clans.items._ClanExtInfoData._make (Runtime class dictionary)
- gui.clans.items._ClanExtInfoData — DECLARES_METHOD → gui.clans.items._ClanExtInfoData._replace (Runtime class dictionary)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.accepts_join_requests (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.created_at (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.leader_id (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.members_count (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.motto (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.name (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.tag (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — DECLARES_PROPERTY → gui.clans.items._ClanExtInfoData.treasury (Runtime property descriptor)
- gui.clans.items._ClanExtInfoData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_METHOD → gui.clans.items._ClanFavouriteAttrs._asdict (Runtime class dictionary)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_METHOD → gui.clans.items._ClanFavouriteAttrs._make (Runtime class dictionary)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_METHOD → gui.clans.items._ClanFavouriteAttrs._replace (Runtime class dictionary)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_PROPERTY → gui.clans.items._ClanFavouriteAttrs.clan_id (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_PROPERTY → gui.clans.items._ClanFavouriteAttrs.favorite_arena_10 (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_PROPERTY → gui.clans.items._ClanFavouriteAttrs.favorite_arena_6 (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_PROPERTY → gui.clans.items._ClanFavouriteAttrs.favorite_arena_8 (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_PROPERTY → gui.clans.items._ClanFavouriteAttrs.favorite_arenas (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs — DECLARES_PROPERTY → gui.clans.items._ClanFavouriteAttrs.favorite_primetime (Runtime property descriptor)
- gui.clans.items._ClanFavouriteAttrs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items._ClanGlobalMapStatsData._asdict (Runtime class dictionary)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items._ClanGlobalMapStatsData._make (Runtime class dictionary)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_METHOD → gui.clans.items._ClanGlobalMapStatsData._replace (Runtime class dictionary)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_lost (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_played (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_played_on_10_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_played_on_6_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_played_on_8_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_won (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_won_on_10_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_won_on_6_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.battles_won_on_8_level (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.influence_points (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.provinces_captured (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — DECLARES_PROPERTY → gui.clans.items._ClanGlobalMapStatsData.provinces_count (Runtime property descriptor)
- gui.clans.items._ClanGlobalMapStatsData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanInviteData — DECLARES_METHOD → gui.clans.items._ClanInviteData._asdict (Runtime class dictionary)
- gui.clans.items._ClanInviteData — DECLARES_METHOD → gui.clans.items._ClanInviteData._make (Runtime class dictionary)
- gui.clans.items._ClanInviteData — DECLARES_METHOD → gui.clans.items._ClanInviteData._replace (Runtime class dictionary)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.account_id (Runtime property descriptor)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.comment (Runtime property descriptor)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.created_at (Runtime property descriptor)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.id (Runtime property descriptor)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.sender_id (Runtime property descriptor)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.status (Runtime property descriptor)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.status_changer_id (Runtime property descriptor)
- gui.clans.items._ClanInviteData — DECLARES_PROPERTY → gui.clans.items._ClanInviteData.updated_at (Runtime property descriptor)
- gui.clans.items._ClanInviteData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanMemberData — DECLARES_METHOD → gui.clans.items._ClanMemberData._asdict (Runtime class dictionary)
- gui.clans.items._ClanMemberData — DECLARES_METHOD → gui.clans.items._ClanMemberData._make (Runtime class dictionary)
- gui.clans.items._ClanMemberData — DECLARES_METHOD → gui.clans.items._ClanMemberData._replace (Runtime class dictionary)
- gui.clans.items._ClanMemberData — DECLARES_PROPERTY → gui.clans.items._ClanMemberData.account_id (Runtime property descriptor)
- gui.clans.items._ClanMemberData — DECLARES_PROPERTY → gui.clans.items._ClanMemberData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanMemberData — DECLARES_PROPERTY → gui.clans.items._ClanMemberData.joined_at (Runtime property descriptor)
- gui.clans.items._ClanMemberData — DECLARES_PROPERTY → gui.clans.items._ClanMemberData.ratings (Runtime property descriptor)
- gui.clans.items._ClanMemberData — DECLARES_PROPERTY → gui.clans.items._ClanMemberData.role_bw_flag (Runtime property descriptor)
- gui.clans.items._ClanMemberData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanProvinceData — DECLARES_METHOD → gui.clans.items._ClanProvinceData._asdict (Runtime class dictionary)
- gui.clans.items._ClanProvinceData — DECLARES_METHOD → gui.clans.items._ClanProvinceData._make (Runtime class dictionary)
- gui.clans.items._ClanProvinceData — DECLARES_METHOD → gui.clans.items._ClanProvinceData._replace (Runtime class dictionary)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.arena_id (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.frontInfo (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.front_name (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.front_name_localized (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.game_map (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.hq_connected (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.periphery (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.pillage_cooldown (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.pillage_end_datetime (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.prime_time (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.province_id (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.province_id_localized (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.revenue (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — DECLARES_PROPERTY → gui.clans.items._ClanProvinceData.turns_owned (Runtime property descriptor)
- gui.clans.items._ClanProvinceData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanRatingsData — DECLARES_METHOD → gui.clans.items._ClanRatingsData._asdict (Runtime class dictionary)
- gui.clans.items._ClanRatingsData — DECLARES_METHOD → gui.clans.items._ClanRatingsData._make (Runtime class dictionary)
- gui.clans.items._ClanRatingsData — DECLARES_METHOD → gui.clans.items._ClanRatingsData._replace (Runtime class dictionary)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.battles_count_avg (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.efficiency (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.fb_battles_count_10_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.fb_battles_count_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.fb_elo_rating_10 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.fb_elo_rating_8 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.fs_battles_count_10_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.fs_battles_count_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.gm_battles_count_28d (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.gm_elo_rating_10 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.gm_elo_rating_10_rank (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.gm_elo_rating_6 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.gm_elo_rating_6_rank (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.gm_elo_rating_8 (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.gm_elo_rating_8_rank (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.wins_ratio_avg (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — DECLARES_PROPERTY → gui.clans.items._ClanRatingsData.xp_avg (Runtime property descriptor)
- gui.clans.items._ClanRatingsData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanSearchData — DECLARES_METHOD → gui.clans.items._ClanSearchData._asdict (Runtime class dictionary)
- gui.clans.items._ClanSearchData — DECLARES_METHOD → gui.clans.items._ClanSearchData._make (Runtime class dictionary)
- gui.clans.items._ClanSearchData — DECLARES_METHOD → gui.clans.items._ClanSearchData._replace (Runtime class dictionary)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.accepts_join_requests (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.clan_id (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.clan_ratings_data (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.created_at (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.leader_id (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.members_count (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.motto (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.name (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.tag (Runtime property descriptor)
- gui.clans.items._ClanSearchData — DECLARES_PROPERTY → gui.clans.items._ClanSearchData.treasury (Runtime property descriptor)
- gui.clans.items._ClanSearchData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items._ClanStrongholdInfoData._asdict (Runtime class dictionary)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items._ClanStrongholdInfoData._make (Runtime class dictionary)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_METHOD → gui.clans.items._ClanStrongholdInfoData._replace (Runtime class dictionary)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.buildings (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_attack_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_attack_efficiency (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_capture_enemy_building_total_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_combat_wins (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_defence_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_defence_efficiency (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_enemy_base_capture_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_hour (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_loss_own_building_total_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_mode_is_activated (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_resource_capture_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_resource_loss_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_success_attack_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.defence_success_defence_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.fb_battles_count_10 (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.fb_battles_count_8 (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.level (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_absolute_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_champion_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_absolute (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_champion (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_fort_resource_in_middle (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_losses (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_middle_battles_count (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.sortie_wins (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — DECLARES_PROPERTY → gui.clans.items._ClanStrongholdInfoData.total_resource_amount (Runtime property descriptor)
- gui.clans.items._ClanStrongholdInfoData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._GlobalMapFrontInfoData — DECLARES_METHOD → gui.clans.items._GlobalMapFrontInfoData._asdict (Runtime class dictionary)
- gui.clans.items._GlobalMapFrontInfoData — DECLARES_METHOD → gui.clans.items._GlobalMapFrontInfoData._make (Runtime class dictionary)
- gui.clans.items._GlobalMapFrontInfoData — DECLARES_METHOD → gui.clans.items._GlobalMapFrontInfoData._replace (Runtime class dictionary)
- gui.clans.items._GlobalMapFrontInfoData — DECLARES_PROPERTY → gui.clans.items._GlobalMapFrontInfoData.front_name (Runtime property descriptor)
- gui.clans.items._GlobalMapFrontInfoData — DECLARES_PROPERTY → gui.clans.items._GlobalMapFrontInfoData.max_vehicle_level (Runtime property descriptor)
- gui.clans.items._GlobalMapFrontInfoData — DECLARES_PROPERTY → gui.clans.items._GlobalMapFrontInfoData.min_vehicle_level (Runtime property descriptor)
- gui.clans.items._GlobalMapFrontInfoData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._HofAttrs — DECLARES_METHOD → gui.clans.items._HofAttrs._asdict (Runtime class dictionary)
- gui.clans.items._HofAttrs — DECLARES_METHOD → gui.clans.items._HofAttrs._make (Runtime class dictionary)
- gui.clans.items._HofAttrs — DECLARES_METHOD → gui.clans.items._HofAttrs._replace (Runtime class dictionary)
- gui.clans.items._HofAttrs — DECLARES_PROPERTY → gui.clans.items._HofAttrs.errors (Runtime property descriptor)
- gui.clans.items._HofAttrs — DECLARES_PROPERTY → gui.clans.items._HofAttrs.status (Runtime property descriptor)
- gui.clans.items._HofAttrs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items._StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items._StrongholdStatisticsData._asdict (Runtime class dictionary)
- gui.clans.items._StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items._StrongholdStatisticsData._make (Runtime class dictionary)
- gui.clans.items._StrongholdStatisticsData — DECLARES_METHOD → gui.clans.items._StrongholdStatisticsData._replace (Runtime class dictionary)
- gui.clans.items._StrongholdStatisticsData — DECLARES_PROPERTY → gui.clans.items._StrongholdStatisticsData.elo_10 (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData — DECLARES_PROPERTY → gui.clans.items._StrongholdStatisticsData.elo_6 (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData — DECLARES_PROPERTY → gui.clans.items._StrongholdStatisticsData.elo_8 (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData — DECLARES_PROPERTY → gui.clans.items._StrongholdStatisticsData.fort_battles_in_28_days (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData — DECLARES_PROPERTY → gui.clans.items._StrongholdStatisticsData.leagues (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData — DECLARES_PROPERTY → gui.clans.items._StrongholdStatisticsData.sorties_in_28_days (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData — DECLARES_PROPERTY → gui.clans.items._StrongholdStatisticsData.stronghold_level (Runtime property descriptor)
- gui.clans.items._StrongholdStatisticsData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.items.datetime — INHERITS → datetime.date (Runtime class __bases__)
- gui.clans.items — EXPOSES_RUNTIME_INSTANCE → gui.clans.items.ClanStrongholdData (Instance found in module global namespace)
- gui.clans.items — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.clans.items — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.clans.items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.clans.items — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:45Z | runtime_introspection | Read-only REPL inventory: 522 symbols and 522 relationships.
