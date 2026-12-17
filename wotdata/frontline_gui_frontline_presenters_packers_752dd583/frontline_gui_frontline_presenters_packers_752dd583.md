# frontline.gui.frontline_presenters_packers runtime API

- Module: frontline.gui.frontline_presenters_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:06Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### frontline.gui.frontline_presenters_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AccountInfo", 
    "AchievementModel", 
    "DetailedStatsParameterModel", 
    "EPIC_BATTLE_TEAM_ID", 
    "FrontlineColumnType", 
    "FrontlineParamType", 
    "FrontlinePlayerInfo", 
    "FrontlineTeamAchievementsPacker", 
    "FrontlineTeamEfficiency", 
    "PlayerInfo", 
    "PlayerModel", 
    "R", 
    "SortingOrder", 
    "Statistics", 
    "TOOLTIPS_CONSTANTS", 
    "TeamStats", 
    "VEHICLE_TAGS", 
    "ValueType", 
    "VehicleStatsModel", 
    "absolute_import", 
    "collectBattleResultsStatsSorting", 
    "fillVehicleModel", 
    "fillViewModelsArray", 
    "getAchievementResultsModel", 
    "getRankAchievementResultsModel", 
    "getTeamPlayerAchievements", 
    "json", 
    "stored_sorting", 
    "typing"
  ]
}

### frontline.gui.frontline_presenters_packers.AccountInfo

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

### frontline.gui.frontline_presenters_packers.AccountInfo._packBadges

- Kind: method
- Signature: (cls, model, badgeInfo, suffixBadge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AccountInfo", 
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

### frontline.gui.frontline_presenters_packers.AccountInfo._packNames

- Kind: method
- Signature: (cls, model, playerInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AccountInfo", 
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

### frontline.gui.frontline_presenters_packers.AchievementModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACHIEVEMENT_LEFT_BLOCK", 
    "ACHIEVEMENT_RIGHT_BLOCK", 
    "RANK", 
    "_initialize", 
    "getGroupID", 
    "getIconName", 
    "getName", 
    "getTooltipArgs", 
    "getTooltipId", 
    "setGroupID", 
    "setIconName", 
    "setName", 
    "setTooltipArgs", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.frontline_presenters_packers.AchievementModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.getTooltipArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.setGroupID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.setTooltipArgs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.AchievementModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.AchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/achievement_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getDetails", 
    "getDetailsType", 
    "setDetails"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model.SimpleStatsParameterModel"
  ]
}

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.getDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.getDetailsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.setDetails

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.frontline_presenters_packers.FrontlineColumnType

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
    "RANK", 
    "RESPAWNS", 
    "SQUAD", 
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

### frontline.gui.frontline_presenters_packers.FrontlineParamType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ATKOBJECTIVES", 
    "DEFOBJECTIVES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo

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

### frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo", 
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
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo", 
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
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker.packModel

- Kind: method
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerAchievementsModel", 
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_packSortingParams", 
    "getAdditionalStatModel", 
    "packModel", 
    "packPlayer", 
    "packVehStatistics"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.getAdditionalStatModel

- Kind: method
- Signature: (cls, isTeamAttacker, key, val1, val2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "isTeamAttacker", 
      "key", 
      "val1", 
      "val2"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerModel", 
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packVehStatistics

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerModel", 
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerInfo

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

### frontline.gui.frontline_presenters_packers.PlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerInfo", 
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

### frontline.gui.frontline_presenters_packers.PlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerInfo", 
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

### frontline.gui.frontline_presenters_packers.PlayerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "efficiencyValues", 
    "getAchievements", 
    "getAchievementsType", 
    "getDatabaseID", 
    "getEfficiencyValuesType", 
    "getIsPersonal", 
    "getPlayerIndex", 
    "getPrebattleID", 
    "getRank", 
    "getRespawns", 
    "getSquadIndex", 
    "getUserNamesType", 
    "getVehiclesStats", 
    "getVehiclesStatsType", 
    "setAchievements", 
    "setDatabaseID", 
    "setIsPersonal", 
    "setPlayerIndex", 
    "setPrebattleID", 
    "setRank", 
    "setRespawns", 
    "setSquadIndex", 
    "setVehiclesStats", 
    "userNames"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.frontline_presenters_packers.PlayerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.efficiencyValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getEfficiencyValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getIsPersonal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getPrebattleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getRespawns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getSquadIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getUserNamesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getVehiclesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.getVehiclesStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setIsPersonal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setPlayerIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setPrebattleID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setRespawns

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setSquadIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.setVehiclesStats

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/player_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.PlayerModel.userNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_presenters_packers.PlayerModel"
}

### frontline.gui.frontline_presenters_packers.SortingOrder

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

### frontline.gui.frontline_presenters_packers.Statistics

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

### frontline.gui.frontline_presenters_packers.Statistics._Statistics__packDetails

- Kind: method
- Signature: (cls, detailsModel, paramType, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics", 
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

### frontline.gui.frontline_presenters_packers.Statistics._Statistics__packParameter

- Kind: method
- Signature: (cls, model, paramSettings, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics", 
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

### frontline.gui.frontline_presenters_packers.Statistics._Statistics__packValue

- Kind: method
- Signature: (cls, model, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics", 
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

### frontline.gui.frontline_presenters_packers.Statistics._getAllParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics", 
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

### frontline.gui.frontline_presenters_packers.Statistics._packParamLabel

- Kind: method
- Signature: (cls, model, paramSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics", 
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

### frontline.gui.frontline_presenters_packers.Statistics.packModel

- Kind: method
- Signature: (cls, model, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.Statistics", 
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

### frontline.gui.frontline_presenters_packers.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### frontline.gui.frontline_presenters_packers.TeamStats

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

### frontline.gui.frontline_presenters_packers.TeamStats._getAlternativeSortingParams

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats", 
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

### frontline.gui.frontline_presenters_packers.TeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats", 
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

### frontline.gui.frontline_presenters_packers.TeamStats._packShownColumns

- Kind: method
- Signature: (cls, columnsModel, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats", 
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

### frontline.gui.frontline_presenters_packers.TeamStats._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats", 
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

### frontline.gui.frontline_presenters_packers.TeamStats._packTeam

- Kind: method
- Signature: (cls, teamModel, teamData, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats", 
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

### frontline.gui.frontline_presenters_packers.TeamStats.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats", 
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

### frontline.gui.frontline_presenters_packers.TeamStats.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.TeamStats", 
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

### frontline.gui.frontline_presenters_packers.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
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

### frontline.gui.frontline_presenters_packers.ValueType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FLOAT", 
    "INTEGER", 
    "TIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getDetailedStatistics", 
    "getDetailedStatisticsType", 
    "getIsGeneralInfo", 
    "getObjectivesDestroyed", 
    "getObjectivesReached", 
    "getVehicleType", 
    "getZoneCaptured", 
    "setDetailedStatistics", 
    "setIsGeneralInfo", 
    "setObjectivesDestroyed", 
    "setObjectivesReached", 
    "setZoneCaptured", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getDetailedStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getDetailedStatisticsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getIsGeneralInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getObjectivesDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getObjectivesReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.getZoneCaptured

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setDetailedStatistics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setIsGeneralInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setObjectivesDestroyed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setObjectivesReached

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.setZoneCaptured

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_stats_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.VehicleStatsModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_presenters_packers.VehicleStatsModel"
}

### frontline.gui.frontline_presenters_packers.collectBattleResultsStatsSorting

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

### frontline.gui.frontline_presenters_packers.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.getAchievementResultsModel

- Kind: function
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achievement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.getRankAchievementResultsModel

- Kind: function
- Signature: (playerRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "playerRank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.frontline_presenters_packers.getTeamPlayerAchievements

- Kind: function
- Signature: (player, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "player", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 160, 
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

- frontline.gui.frontline_presenters_packers.AccountInfo — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AccountInfo._packBadges (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AccountInfo — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AccountInfo._packNames (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AccountInfo — INHERITS → gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.getGroupID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.getIconName (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.getName (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.getTooltipArgs (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.getTooltipId (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.setGroupID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.setIconName (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.setName (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.setTooltipArgs (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.AchievementModel.setTooltipId (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.AchievementModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.getDetails (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.getDetailsType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel.setDetails (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.DetailedStatsParameterModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model.SimpleStatsParameterModel (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineColumnType — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineParamType — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo._packAccountInfo (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlinePlayerInfo — INHERITS → gui.battle_results.presenters.packers.user_info.PlayerInfo (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamAchievementsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency._packSortingParams (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.getAdditionalStatModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packPlayer (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency.packVehStatistics (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.FrontlineTeamEfficiency — INHERITS → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.PlayerInfo — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerInfo._packAccountInfo (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerInfo — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerInfo.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getAchievements (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getAchievementsType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getDatabaseID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getIsPersonal (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getPlayerIndex (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getPrebattleID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getRank (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getRespawns (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getSquadIndex (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getUserNamesType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getVehiclesStats (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.getVehiclesStatsType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setAchievements (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setDatabaseID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setIsPersonal (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setPlayerIndex (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setPrebattleID (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setRank (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setRespawns (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setSquadIndex (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.PlayerModel.setVehiclesStats (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_PROPERTY → frontline.gui.frontline_presenters_packers.PlayerModel.efficiencyValues (Runtime property descriptor)
- frontline.gui.frontline_presenters_packers.PlayerModel — DECLARES_PROPERTY → frontline.gui.frontline_presenters_packers.PlayerModel.userNames (Runtime property descriptor)
- frontline.gui.frontline_presenters_packers.PlayerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.SortingOrder — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.Statistics — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.Statistics._Statistics__packDetails (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.Statistics._Statistics__packParameter (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.Statistics._Statistics__packValue (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.Statistics._getAllParameters (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.Statistics._packParamLabel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.Statistics.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.Statistics — INHERITS → gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.TeamStats — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.TeamStats._packEfficiency (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.TeamStats._packShownColumns (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.TeamStats._packSortingParams (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.TeamStats._packTeam (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.TeamStats.packModel (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.TeamStats.packPlayer (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.TeamStats — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.ValueType — INHERITS → enum.IntEnum (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.getDetailedStatistics (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.getDetailedStatisticsType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.getIsGeneralInfo (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.getObjectivesDestroyed (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.getObjectivesReached (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.getVehicleType (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.getZoneCaptured (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.setDetailedStatistics (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.setIsGeneralInfo (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.setObjectivesDestroyed (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.setObjectivesReached (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_METHOD → frontline.gui.frontline_presenters_packers.VehicleStatsModel.setZoneCaptured (Runtime class dictionary)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — DECLARES_PROPERTY → frontline.gui.frontline_presenters_packers.VehicleStatsModel.vehicle (Runtime property descriptor)
- frontline.gui.frontline_presenters_packers.VehicleStatsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.frontline_presenters_packers — IMPORTS → gui.battle_results.stored_sorting (Runtime module namespace reference)
- frontline.gui.frontline_presenters_packers — IMPORTS → json (Runtime module namespace reference)
- frontline.gui.frontline_presenters_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:06Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 100 relationships.
