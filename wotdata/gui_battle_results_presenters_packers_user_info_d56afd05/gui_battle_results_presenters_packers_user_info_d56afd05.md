# gui.battle_results.presenters.packers.user_info runtime API

- Module: gui.battle_results.presenters.packers.user_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:39Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.user_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountInfo", 
    "DEATH_REASON_ALIVE", 
    "IBattleResultsPacker", 
    "PersonalInfo", 
    "PlayerInfo", 
    "UserNameModel", 
    "UserNames", 
    "UserStatus", 
    "_RECORD", 
    "getUserNames", 
    "isPersonalBattleResult", 
    "isRealNameVisible", 
    "typing"
  ]
}

### gui.battle_results.presenters.packers.user_info.AccountInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_packBadges", 
    "_packNames"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.user_info.UserNames"
  ]
}

### gui.battle_results.presenters.packers.user_info.AccountInfo._packBadges

- Kind: method
- Signature: (cls, model, badgeInfo, suffixBadge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.AccountInfo"
}

### gui.battle_results.presenters.packers.user_info.AccountInfo._packNames

- Kind: method
- Signature: (cls, model, playerInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.AccountInfo"
}

### gui.battle_results.presenters.packers.user_info.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.presenters.packers.user_info.IBattleResultsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.user_info.IBattleResultsPacker.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.IBattleResultsPacker"
}

### gui.battle_results.presenters.packers.user_info.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.IBattleResultsPacker"
}

### gui.battle_results.presenters.packers.user_info.PersonalInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### gui.battle_results.presenters.packers.user_info.PersonalInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.PersonalInfo"
}

### gui.battle_results.presenters.packers.user_info.PlayerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_packAccountInfo", 
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.user_info.PlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.PlayerInfo"
}

### gui.battle_results.presenters.packers.user_info.PlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.PlayerInfo"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "IGR_TYPE_BASE", 
    "IGR_TYPE_NONE", 
    "IGR_TYPE_PREMIUM", 
    "_initialize", 
    "badge", 
    "getBadgeType", 
    "getClanAbbrev", 
    "getDatabaseID", 
    "getHiddenUserName", 
    "getIgrType", 
    "getIsFakeNameVisible", 
    "getIsKilled", 
    "getIsTeamKiller", 
    "getSuffixBadgeType", 
    "getUserName", 
    "setClanAbbrev", 
    "setDatabaseID", 
    "setHiddenUserName", 
    "setIgrType", 
    "setIsFakeNameVisible", 
    "setIsKilled", 
    "setIsTeamKiller", 
    "setUserName", 
    "suffixBadge"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.user_info.UserNameModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getBadgeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getHiddenUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getIgrType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getIsFakeNameVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getIsKilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getIsTeamKiller

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getSuffixBadgeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.setClanAbbrev

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.setHiddenUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.setIgrType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.setIsFakeNameVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.setIsKilled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.setIsTeamKiller

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNameModel.suffixBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNameModel"
}

### gui.battle_results.presenters.packers.user_info.UserNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_packBadges", 
    "_packNames", 
    "_setBadges", 
    "packBaseUserNames", 
    "packFullUserNames"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.user_info.UserNames._packBadges

- Kind: method
- Signature: (cls, model, badgeInfo, suffixBadge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

### gui.battle_results.presenters.packers.user_info.UserNames._packNames

- Kind: method
- Signature: (cls, model, playerInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

### gui.battle_results.presenters.packers.user_info.UserNames._setBadges

- Kind: method
- Signature: (cls, model, reusable, playerDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

### gui.battle_results.presenters.packers.user_info.UserNames.packBaseUserNames

- Kind: method
- Signature: (cls, model, playerInfo, vehicleInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

### gui.battle_results.presenters.packers.user_info.UserNames.packFullUserNames

- Kind: method
- Signature: (cls, model, vehicleInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserNames"
}

### gui.battle_results.presenters.packers.user_info.UserStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_USER_INFO_PACKER", 
    "packUserStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.user_info.UserStatus.packUserStatus

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.user_info.UserStatus"
}

### gui.battle_results.presenters.packers.user_info._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.user_info.getUserNames

- Kind: function
- Signature: (playerInfo, isPlayerRealNameVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.user_info.isPersonalBattleResult

- Kind: function
- Signature: (summarizeInfo, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.user_info.isRealNameVisible

- Kind: function
- Signature: (reusable, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.packers.user_info.AccountInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.AccountInfo._packBadges (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.AccountInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.AccountInfo._packNames (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.AccountInfo — INHERITS → gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.IBattleResultsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.PersonalInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.PersonalInfo.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.PersonalInfo — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.PlayerInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.PlayerInfo._packAccountInfo (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.PlayerInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.PlayerInfo.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.PlayerInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getBadgeType (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getDatabaseID (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getHiddenUserName (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getIgrType (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getIsFakeNameVisible (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getIsKilled (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getIsTeamKiller (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getSuffixBadgeType (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.getUserName (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.setClanAbbrev (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.setDatabaseID (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.setHiddenUserName (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.setIgrType (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.setIsFakeNameVisible (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.setIsKilled (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.setIsTeamKiller (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNameModel.setUserName (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_PROPERTY → gui.battle_results.presenters.packers.user_info.UserNameModel.badge (Runtime property descriptor)
- gui.battle_results.presenters.packers.user_info.UserNameModel — DECLARES_PROPERTY → gui.battle_results.presenters.packers.user_info.UserNameModel.suffixBadge (Runtime property descriptor)
- gui.battle_results.presenters.packers.user_info.UserNameModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.UserNames — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNames._packBadges (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNames._packNames (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNames._setBadges (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNames.packBaseUserNames (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserNames.packFullUserNames (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info.UserStatus — DECLARES_METHOD → gui.battle_results.presenters.packers.user_info.UserStatus.packUserStatus (Runtime class dictionary)
- gui.battle_results.presenters.packers.user_info.UserStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.user_info — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:07Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 43 relationships.
