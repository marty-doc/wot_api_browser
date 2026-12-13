# comp7.gui.impl.lobby.battle_results.comp7_packers runtime API

- Module: comp7.gui.impl.lobby.battle_results.comp7_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:45Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.comp7_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AccountInfo", 
    "COMP7_PARAMETERS_UPDATE", 
    "Comp7ColumnType", 
    "Comp7ParamType", 
    "Comp7PlayerInfo", 
    "Comp7PlayerModel", 
    "Comp7Statistics", 
    "Comp7StatsEfficiencyModel", 
    "Comp7TeamEfficiency", 
    "Comp7UserStatus", 
    "PlayerInfo", 
    "REGULAR_PARAMETERS", 
    "SortingOrder", 
    "Statistics", 
    "TeamAchievementsPacker", 
    "TeamStats", 
    "UserStatus", 
    "VEHICLE_TAGS", 
    "_VehicleTags", 
    "absolute_import", 
    "collectBattleResultsStatsSorting", 
    "comp7_shared", 
    "deepcopy", 
    "getPlayerDivisionByRankAndIndex", 
    "stored_sorting", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo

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

### comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo._packBadges

- Kind: method
- Signature: (cls, model, badgeInfo, suffixBadge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo._packNames

- Kind: method
- Signature: (cls, model, playerInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7ColumnType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DAMAGE", 
    "FRAG", 
    "MEDAL", 
    "PLAYER", 
    "PRESTIGEPOINTS", 
    "RANK", 
    "SQUAD", 
    "VEHICLE", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7ParamType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ARTILLERYSTRIKE", 
    "CAPTUREDPOINTSOFINTEREST", 
    "CAPTUREPOINTSVAL", 
    "DAMAGEASSISTED", 
    "DAMAGEASSISTEDSELF", 
    "DAMAGEASSISTEDSTUN", 
    "DAMAGEASSISTEDSTUNSELF", 
    "DAMAGEBLOCKEDBYARMOR", 
    "DAMAGEDEALT", 
    "DAMAGEDEALTBYSKILLS", 
    "DAMAGEDKILLED", 
    "DIRECTHITSRECEIVED", 
    "EXPLOSIONHITS", 
    "EXPLOSIONHITSRECEIVED", 
    "HEALED", 
    "HITS", 
    "MILEAGE", 
    "NODAMAGEDIRECTHITSRECEIVED", 
    "PIERCINGSRECEIVED", 
    "ROLESKILLUSED", 
    "SHOTS", 
    "SNIPERDAMAGEDEALT", 
    "SPOTTED", 
    "STUNDURATION", 
    "STUNNUM", 
    "TEAMHITSDAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo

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
    "gui.battle_results.presenters.packers.user_info.PlayerInfo"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "NO_PLATOON_SQUAD_INDEX", 
    "SUPER_PLATOON_SQUAD_INDEX", 
    "_initialize", 
    "efficiencyValues", 
    "getDivision", 
    "getEfficiencyValuesType", 
    "getIsQualification", 
    "getRank", 
    "setDivision", 
    "setIsQualification", 
    "setRank"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.random.random_player_model.RandomPlayerModel"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.efficiencyValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.getDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.getEfficiencyValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.getIsQualification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.setDivision

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.setIsQualification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7Statistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7Statistics__ALL_PARAMETERS", 
    "_STATS_PARAMETERS", 
    "_getAllParameters"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7Statistics._getAllParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7Statistics"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getPrestigePoints", 
    "setPrestigePoints"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.stats_efficiency_model.StatsEfficiencyModel"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel.getPrestigePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel.setPrestigePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_STATS_PACKER", 
    "_packEfficiency", 
    "_packSortingParams", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7UserStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_USER_INFO_PACKER"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.user_info.UserStatus"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo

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

### comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.SortingOrder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ASC", 
    "DESC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_STATS_PARAMETERS", 
    "_Statistics__ALL_PARAMETERS", 
    "_Statistics__packDetails", 
    "_Statistics__packParameter", 
    "_Statistics__packValue", 
    "_getAllParameters", 
    "_packParamLabel", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IStatisticsPacker"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._Statistics__packDetails

- Kind: method
- Signature: (cls, detailsModel, paramType, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._Statistics__packParameter

- Kind: method
- Signature: (cls, model, paramSettings, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._Statistics__packValue

- Kind: method
- Signature: (cls, model, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._getAllParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._packParamLabel

- Kind: method
- Signature: (cls, model, paramSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics.packModel

- Kind: method
- Signature: (cls, model, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TeamAchievementsPacker__setAchievementsResults", 
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults

- Kind: method
- Signature: (cls, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker.packModel

- Kind: method
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_SORTING_PRIORITIES", 
    "_STATS_PACKER", 
    "_STATS_VALUES_COLUMNS", 
    "_getAlternativeSortingParams", 
    "_packEfficiency", 
    "_packShownColumns", 
    "_packSortingParams", 
    "_packTeam", 
    "packModel", 
    "packPlayer"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._getAlternativeSortingParams

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._packShownColumns

- Kind: method
- Signature: (cls, columnsModel, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._packTeam

- Kind: method
- Signature: (cls, teamModel, teamData, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.UserStatus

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

### comp7.gui.impl.lobby.battle_results.comp7_packers.UserStatus.packUserStatus

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_packers.UserStatus"
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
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

### comp7.gui.impl.lobby.battle_results.comp7_packers.collectBattleResultsStatsSorting

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.comp7_packers.getPlayerDivisionByRankAndIndex

- Kind: function
- Signature: (*args, **kwargs)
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

- comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo._packBadges (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo._packNames (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.AccountInfo — INHERITS → gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7ColumnType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7ParamType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo._packAccountInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo.packModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerInfo — INHERITS → gui.battle_results.presenters.packers.user_info.PlayerInfo (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.getDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.getIsQualification (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.setDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.setIsQualification (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel.efficiencyValues (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7PlayerModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.random.random_player_model.RandomPlayerModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7Statistics — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7Statistics._getAllParameters (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7Statistics — INHERITS → gui.battle_results.presenters.packers.team.statistics_packer.Statistics (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel.getPrestigePoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel.setPrestigePoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7StatsEfficiencyModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.stats_efficiency_model.StatsEfficiencyModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency._packEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency._packSortingParams (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency.packModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7TeamEfficiency — INHERITS → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Comp7UserStatus — INHERITS → gui.battle_results.presenters.packers.user_info.UserStatus (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo._packAccountInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo.packModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.PlayerInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.SortingOrder — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._Statistics__packDetails (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._Statistics__packParameter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._Statistics__packValue (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._getAllParameters (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics._packParamLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics.packModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.Statistics — INHERITS → gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker.packModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamAchievementsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._packEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._packShownColumns (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._packSortingParams (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats._packTeam (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats.packModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats.packPlayer (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.TeamStats — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.UserStatus — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.comp7_packers.UserStatus.packUserStatus (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_packers.UserStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_packers — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.comp7_packers — IMPORTS → gui.battle_results.stored_sorting (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.comp7_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:57Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 57 relationships.
