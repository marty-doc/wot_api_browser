# comp7_light.gui.impl.lobby.battle_results.comp7_light_packers runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.comp7_light_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:03Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AccountInfo", 
    "COMP7_LIGHT_PARAMETERS_UPDATE", 
    "Comp7LightColumnType", 
    "Comp7LightPlayerInfo", 
    "Comp7LightPlayerModel", 
    "Comp7LightStatistics", 
    "Comp7LightStatsEfficiencyModel", 
    "Comp7LightTeamEfficiency", 
    "Comp7LightUserStatus", 
    "PlayerInfo", 
    "REGULAR_PARAMETERS", 
    "SortingOrder", 
    "Statistics", 
    "TeamAchievementsPacker", 
    "TeamStats", 
    "UserStatus", 
    "absolute_import", 
    "collectBattleResultsStatsSorting", 
    "deepcopy", 
    "detailed_stats_model", 
    "stored_sorting", 
    "typing"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_packBadges", 
    "_packNames"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.user_info.UserNames"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo._packBadges

- Kind: method
- Signature: (cls, model, badgeInfo, suffixBadge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "badgeInfo", 
      "suffixBadge"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/user_info.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo._packNames

- Kind: method
- Signature: (cls, model, playerInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "playerInfo", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/user_info.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightColumnType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DAMAGE", 
    "FRAG", 
    "MEDAL", 
    "PLAYER", 
    "PRESTIGEPOINTS", 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_packAccountInfo", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.user_info.PlayerInfo"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "vehicleSumInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_packers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "vehicleSumInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_packers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NO_PLATOON_SQUAD_INDEX", 
    "SUPER_PLATOON_SQUAD_INDEX", 
    "_initialize", 
    "efficiencyValues", 
    "getEfficiencyValuesType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.random.random_player_model.RandomPlayerModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_player_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel.efficiencyValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel.getEfficiencyValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_player_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Comp7LightStatistics__ALL_PARAMETERS", 
    "_STATS_PARAMETERS", 
    "_getAllParameters"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.statistics_packer.Statistics"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics._getAllParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_packers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getPrestigePoints", 
    "setPrestigePoints"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.stats_efficiency_model.StatsEfficiencyModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_stats_efficiency_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel.getPrestigePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_stats_efficiency_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel.setPrestigePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_stats_efficiency_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "efficiencyModel", 
      "summarizeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_packers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_packers.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_packers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightUserStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_USER_INFO_PACKER"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.user_info.UserStatus"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_packAccountInfo", 
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "vehicleSumInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/user_info.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "vehicleSumInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/user_info.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.SortingOrder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packDetails

- Kind: method
- Signature: (cls, detailsModel, paramType, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "detailsModel", 
      "paramType", 
      "info", 
      "battleResults"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packParameter

- Kind: method
- Signature: (cls, model, paramSettings, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "paramSettings", 
      "info", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packValue

- Kind: method
- Signature: (cls, model, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "values"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._getAllParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._packParamLabel

- Kind: method
- Signature: (cls, model, paramSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "paramSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics.packModel

- Kind: method
- Signature: (cls, model, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "info", 
      "battleResults"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TeamAchievementsPacker__setAchievementsResults", 
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults

- Kind: method
- Signature: (cls, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "achievement"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker.packModel

- Kind: method
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerAchievementsModel", 
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._getAlternativeSortingParams

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "efficiencyModel", 
      "summarizeInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packShownColumns

- Kind: method
- Signature: (cls, columnsModel, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "columnsModel", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packTeam

- Kind: method
- Signature: (cls, teamModel, teamData, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "teamModel", 
      "teamData", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerModel", 
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/team_stats_packer.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_USER_INFO_PACKER", 
    "packUserStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus.packUserStatus

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "vehicleSumInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/user_info.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.collectBattleResultsStatsSorting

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.deepcopy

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo._packBadges (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo._packNames (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.AccountInfo — INHERITS → gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightColumnType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo._packAccountInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerInfo — INHERITS → gui.battle_results.presenters.packers.user_info.PlayerInfo (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel.efficiencyValues (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightPlayerModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.random.random_player_model.RandomPlayerModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics._getAllParameters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatistics — INHERITS → gui.battle_results.presenters.packers.team.statistics_packer.Statistics (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel.getPrestigePoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel.setPrestigePoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightStatsEfficiencyModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.stats_efficiency_model.StatsEfficiencyModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._packEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency._packSortingParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightTeamEfficiency — INHERITS → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Comp7LightUserStatus — INHERITS → gui.battle_results.presenters.packers.user_info.UserStatus (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo._packAccountInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.PlayerInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.SortingOrder — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packDetails (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packParameter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._Statistics__packValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._getAllParameters (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics._packParamLabel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.Statistics — INHERITS → gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamAchievementsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packShownColumns (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packSortingParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats._packTeam (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats.packPlayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.TeamStats — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus.packUserStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers.UserStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers — IMPORTS → comp7_light.gui.impl.gen.view_models.views.lobby.battle_results.comp7_light_detailed_stats_parameter_model (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers — IMPORTS → gui.battle_results.stored_sorting (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:03Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 49 relationships.
