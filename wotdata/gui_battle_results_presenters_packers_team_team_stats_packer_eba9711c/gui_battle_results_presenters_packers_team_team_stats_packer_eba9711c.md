# gui.battle_results.presenters.packers.team.team_stats_packer runtime API

- Module: gui.battle_results.presenters.packers.team.team_stats_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:21Z
- Symbols: 89
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.team.team_stats_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "IBattleResultsPacker", 
    "PlayerInfo", 
    "PlayerModel", 
    "PostbattleAchievementModel", 
    "SortingOrder", 
    "Statistics", 
    "TeamAchievementsPacker", 
    "TeamStats", 
    "TeamStatsColumnTypes", 
    "TeamStatsModel", 
    "VEHICLE_TAGS", 
    "_CAPS", 
    "_VehicleTags", 
    "collectBattleResultsStatsSorting", 
    "fillVehicleModel", 
    "fillViewModelsArray", 
    "getTeamPlayerAchievements", 
    "stored_sorting", 
    "typing"
  ]
}

### gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx", 
      "isFullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo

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

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "efficiencyValues", 
    "getDatabaseID", 
    "getDetailedStatistics", 
    "getDetailedStatisticsType", 
    "getEfficiencyValuesType", 
    "getIsPersonal", 
    "getPlayerIndex", 
    "getSquadIndex", 
    "getUserNamesType", 
    "getUserStatusType", 
    "getVehicleType", 
    "setDatabaseID", 
    "setDetailedStatistics", 
    "setIsPersonal", 
    "setPlayerIndex", 
    "setSquadIndex", 
    "userNames", 
    "userStatus", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.efficiencyValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDetailedStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDetailedStatisticsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getEfficiencyValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getIsPersonal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getSquadIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getUserNamesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getUserStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setDetailedStatistics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setIsPersonal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setPlayerIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setSquadIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/player_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.userNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.userStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel"
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACHIEVEMENT_LEFT_BLOCK", 
    "ACHIEVEMENT_RIGHT_BLOCK", 
    "MARK_OF_MASTERY", 
    "MARK_ON_GUN", 
    "_initialize", 
    "getGroupID", 
    "getIconName", 
    "getIsEpic", 
    "getName", 
    "getTooltipArgs", 
    "getTooltipId", 
    "setGroupID", 
    "setIconName", 
    "setIsEpic", 
    "setName", 
    "setTooltipArgs", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getIsEpic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getTooltipArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setGroupID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setIsEpic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setTooltipArgs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/postbattle_achievement_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.SortingOrder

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

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics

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

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packDetails

- Kind: method
- Signature: (cls, detailsModel, paramType, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packParameter

- Kind: method
- Signature: (cls, model, paramSettings, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packValue

- Kind: method
- Signature: (cls, model, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._getAllParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._packParamLabel

- Kind: method
- Signature: (cls, model, paramSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.Statistics.packModel

- Kind: method
- Signature: (cls, model, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.Statistics", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker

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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults

- Kind: method
- Signature: (cls, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker.packModel

- Kind: method
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats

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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._getAlternativeSortingParams

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packShownColumns

- Kind: method
- Signature: (cls, columnsModel, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packTeam

- Kind: method
- Signature: (cls, teamModel, teamData, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DAMAGE", 
    "FRAG", 
    "PLAYER", 
    "SQUAD", 
    "VEHICLE", 
    "XP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_column_types.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getAllies", 
    "getAlliesType", 
    "getEnemies", 
    "getEnemiesType", 
    "getShownValueColumns", 
    "getShownValueColumnsType", 
    "getSortingColumn", 
    "getSortingOrder", 
    "onStatsSorted", 
    "setAllies", 
    "setEnemies", 
    "setShownValueColumns", 
    "setSortingColumn", 
    "setSortingOrder"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getAllies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getAlliesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getEnemies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getEnemiesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getShownValueColumns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getShownValueColumnsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getSortingColumn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getSortingOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setAllies

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setEnemies

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setShownValueColumns

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setSortingColumn

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setSortingOrder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/team_stats_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.team_stats_packer.VEHICLE_TAGS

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

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS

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

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.team_stats_packer._CAPS", 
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

### gui.battle_results.presenters.packers.team.team_stats_packer.collectBattleResultsStatsSorting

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

### gui.battle_results.presenters.packers.team.team_stats_packer.fillVehicleModel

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

### gui.battle_results.presenters.packers.team.team_stats_packer.fillViewModelsArray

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

### gui.battle_results.presenters.packers.team.team_stats_packer.getTeamPlayerAchievements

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

- gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.IBattleResultsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo._packAccountInfo (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDatabaseID (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDetailedStatistics (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getDetailedStatisticsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getIsPersonal (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getPlayerIndex (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getSquadIndex (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getUserNamesType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getUserStatusType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.getVehicleType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setDatabaseID (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setDetailedStatistics (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setIsPersonal (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setPlayerIndex (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.setSquadIndex (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.efficiencyValues (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.userNames (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.userStatus (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — DECLARES_PROPERTY → gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel.vehicle (Runtime property descriptor)
- gui.battle_results.presenters.packers.team.team_stats_packer.PlayerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getGroupID (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getIconName (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getIsEpic (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getName (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getTooltipArgs (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.getTooltipId (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setGroupID (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setIconName (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setIsEpic (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setName (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setTooltipArgs (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel.setTooltipId (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.PostbattleAchievementModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.SortingOrder — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packParameter (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._Statistics__packValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._getAllParameters (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.Statistics._packParamLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.Statistics.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.Statistics — INHERITS → gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamAchievementsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsColumnTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getAllies (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getAlliesType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getEnemies (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getEnemiesType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getShownValueColumns (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getShownValueColumnsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getSortingColumn (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.getSortingOrder (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setAllies (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setEnemies (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setShownValueColumns (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setSortingColumn (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel.setSortingOrder (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStatsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packEfficiency (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packShownColumns (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packSortingParams (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats._packTeam (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats.packPlayer (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.check (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.get (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer._CAPS — DECLARES_METHOD → gui.battle_results.presenters.packers.team.team_stats_packer._CAPS.init (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.team_stats_packer — IMPORTS → gui.battle_results.stored_sorting (Runtime module namespace reference)
- gui.battle_results.presenters.packers.team.team_stats_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:21Z | runtime_introspection | Read-only REPL inventory: 89 symbols and 85 relationships.
