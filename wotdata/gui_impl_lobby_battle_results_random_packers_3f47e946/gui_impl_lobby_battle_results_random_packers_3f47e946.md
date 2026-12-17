# gui.impl.lobby.battle_results.random_packers runtime API

- Module: gui.impl.lobby.battle_results.random_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:56Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.random_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountInfo", 
    "PlayerInfo", 
    "RandomColumnType", 
    "RandomPlayerInfo", 
    "RandomPlayerModel", 
    "RandomTeamEfficiency", 
    "RandomUserStatus", 
    "SortingOrder", 
    "TeamAchievementsPacker", 
    "TeamStats", 
    "UserStatus", 
    "collectBattleResultsStatsSorting", 
    "stored_sorting", 
    "typing"
  ]
}

### gui.impl.lobby.battle_results.random_packers.AccountInfo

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

### gui.impl.lobby.battle_results.random_packers.AccountInfo._packBadges

- Kind: method
- Signature: (cls, model, badgeInfo, suffixBadge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.AccountInfo", 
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

### gui.impl.lobby.battle_results.random_packers.AccountInfo._packNames

- Kind: method
- Signature: (cls, model, playerInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.AccountInfo", 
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

### gui.impl.lobby.battle_results.random_packers.PlayerInfo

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

### gui.impl.lobby.battle_results.random_packers.PlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.PlayerInfo", 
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

### gui.impl.lobby.battle_results.random_packers.PlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.PlayerInfo", 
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

### gui.impl.lobby.battle_results.random_packers.RandomColumnType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DAMAGE", 
    "FRAG", 
    "MEDAL", 
    "PLAYER", 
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

### gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo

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

### gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo._packAccountInfo

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo", 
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
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_packers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo", 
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
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_packers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getAchievements", 
    "getAchievementsType", 
    "getPrebattleID", 
    "getUserNamesType", 
    "getUserStatusType", 
    "setAchievements", 
    "setPrebattleID", 
    "userNames", 
    "userStatus"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.player_model.PlayerModel"
  ]
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_player_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_player_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_player_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getPrebattleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_player_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getUserNamesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_player_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getUserStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_player_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_player_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.setPrebattleID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_player_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.userNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

### gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.userStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomPlayerModel"
}

### gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_packSortingParams", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

### gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_packers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_packers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_packers.RandomUserStatus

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

### gui.impl.lobby.battle_results.random_packers.SortingOrder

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

### gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker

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

### gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults

- Kind: method
- Signature: (cls, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker", 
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

### gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker.packModel

- Kind: method
- Signature: (cls, playerAchievementsModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker", 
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

### gui.impl.lobby.battle_results.random_packers.TeamStats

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

### gui.impl.lobby.battle_results.random_packers.TeamStats._getAlternativeSortingParams

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats", 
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

### gui.impl.lobby.battle_results.random_packers.TeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats", 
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

### gui.impl.lobby.battle_results.random_packers.TeamStats._packShownColumns

- Kind: method
- Signature: (cls, columnsModel, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats", 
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

### gui.impl.lobby.battle_results.random_packers.TeamStats._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats", 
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

### gui.impl.lobby.battle_results.random_packers.TeamStats._packTeam

- Kind: method
- Signature: (cls, teamModel, teamData, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats", 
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

### gui.impl.lobby.battle_results.random_packers.TeamStats.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats", 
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

### gui.impl.lobby.battle_results.random_packers.TeamStats.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.TeamStats", 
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

### gui.impl.lobby.battle_results.random_packers.UserStatus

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

### gui.impl.lobby.battle_results.random_packers.UserStatus.packUserStatus

- Kind: method
- Signature: (cls, model, battleResults, vehicleSumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_packers.UserStatus", 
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

### gui.impl.lobby.battle_results.random_packers.collectBattleResultsStatsSorting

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_results.random_packers.AccountInfo — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.AccountInfo._packBadges (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.AccountInfo — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.AccountInfo._packNames (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.AccountInfo — INHERITS → gui.battle_results.presenters.packers.user_info.UserNames (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.PlayerInfo — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.PlayerInfo._packAccountInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.PlayerInfo — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.PlayerInfo.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.PlayerInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomColumnType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo._packAccountInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerInfo — INHERITS → gui.battle_results.presenters.packers.user_info.PlayerInfo (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getPrebattleID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getUserNamesType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.getUserStatusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.setPrebattleID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.userNames (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_packers.RandomPlayerModel.userStatus (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_packers.RandomPlayerModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.player_model.PlayerModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency._packSortingParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.RandomTeamEfficiency — INHERITS → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.RandomUserStatus — INHERITS → gui.battle_results.presenters.packers.user_info.UserStatus (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.SortingOrder — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker._TeamAchievementsPacker__setAchievementsResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamAchievementsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.TeamStats — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamStats._packEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamStats._packShownColumns (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamStats._packSortingParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamStats._packTeam (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamStats.packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.TeamStats.packPlayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.TeamStats — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers.UserStatus — DECLARES_METHOD → gui.impl.lobby.battle_results.random_packers.UserStatus.packUserStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_packers.UserStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_packers — IMPORTS → gui.battle_results.stored_sorting (Runtime module namespace reference)
- gui.impl.lobby.battle_results.random_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:56Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 41 relationships.
