# fun_random.gui.battle_results.packers.fun_packers runtime API

- Module: fun_random.gui.battle_results.packers.fun_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:12Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.packers.fun_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BattleInfo", 
    "EfficiencyParamConstants", 
    "FunAssetPacksMixin", 
    "FunBattleType", 
    "FunEfficiencyParameterCount", 
    "FunPlayerModel", 
    "FunRandomBattleInfo", 
    "FunRandomPersonalEfficiency", 
    "FunRandomPersonalRewards", 
    "FunRandomPremiumPlus", 
    "FunRandomRewardItemModel", 
    "FunRandomTeamStats", 
    "FunRewardTypes", 
    "FunStatsEfficiencyModel", 
    "FunStatsEfficiencyParamModel", 
    "FunSubModesWatcher", 
    "ManageableXpMultiplier", 
    "PersonalEfficiency", 
    "PersonalRewards", 
    "SortingOrder", 
    "StatsValueType", 
    "TeamStats", 
    "TeamStatsColumnTypes", 
    "VEHICLE_CLASS_NAME", 
    "absolute_import", 
    "getEventID", 
    "getLeftAdditionalBonus", 
    "getTotalCreditsToShow", 
    "getTotalCrystalsToShow", 
    "getTotalFreeXPToShow", 
    "getTotalGoldToShow", 
    "getTotalTMenXPToShow", 
    "getTotalXPToShow", 
    "isAdditionalXpBonusAvailable", 
    "isCreditsShown", 
    "isCrystalShown", 
    "isFreeXpShown", 
    "isFunAddXpBonusStatusAcceptable", 
    "isGoldShown", 
    "isTmenXpShown", 
    "isXpShown", 
    "time_utils", 
    "typing"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFinishReasonResource", 
    "_getWinStatus", 
    "_packTeamResult", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getFinishReasonResource

- Kind: method
- Signature: (cls, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "reusable", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/battle_info.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getWinStatus

- Kind: method
- Signature: (cls, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "reusable", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/battle_info.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo._packTeamResult

- Kind: method
- Signature: (cls, model, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "reusable", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/battle_info.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/battle_info.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAPTURE_POINTS", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "DROPPED_CAPTURE_POINTS", 
    "KILLS", 
    "SPOTTED", 
    "STUN", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/efficiency_param_constants.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunBattleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RACE", 
    "STANDARD", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunBattleType._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunBattleType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_battle_type.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunEfficiencyParameterCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MAX", 
    "MIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel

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

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.efficiencyValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatisticsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getEfficiencyValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getIsPersonal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getSquadIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserNamesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDetailedStatistics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setIsPersonal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setPlayerIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setSquadIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_player_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.userNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.userStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BATTLE_TYPE", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.battle_info.BattleInfo", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_packers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_DEFAULT_PARAMS", 
    "_PARAMETERS", 
    "_getParameterList"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency._getParameterList

- Kind: method
- Signature: (cls, vehicle, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_packers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_AVAILABLE_REWARDS", 
    "_ITEM_MODEL_CLS", 
    "_REWARDS_TO_CONDITION_MAP", 
    "_REWARD_GETTERS"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getXpAdditionalBonusStatus", 
    "_updateLeftCount"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._getXpAdditionalBonusStatus

- Kind: method
- Signature: (cls, arenaUniqueID, reusable, hasPremiumPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "arenaUniqueID", 
      "reusable", 
      "hasPremiumPlus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_packers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._updateLeftCount

- Kind: method
- Signature: (cls, model, wasPremiumPlusInBattle, hasPremiumPlus, hasWotPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "wasPremiumPlusInBattle", 
      "hasPremiumPlus", 
      "hasWotPlus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_packers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.reward_item_model.RewardItemModel"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_reward_item_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PLAYER_MODEL_CLS", 
    "_SORTING_PRIORITIES", 
    "_STATS_EFFICIENCY", 
    "_packEfficiency"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "efficiencyModel", 
      "summarizeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_packers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTALS", 
    "FREE_XP", 
    "GOLD", 
    "TANKMEN_XP", 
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

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getParameters", 
    "getParametersType", 
    "setParameters"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParameters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParametersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.setParameters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getParamValueType", 
    "getValue", 
    "setParamValueType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_param_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getParamValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_param_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_param_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setParamValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_param_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_param_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ManageableXpMultiplier__itemsCache", 
    "_ManageableXpMultiplier__lobbyContext", 
    "_ManageableXpMultiplier__wotPlusController", 
    "_getXpAdditionalBonusStatus", 
    "_updateLeftCount", 
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._getXpAdditionalBonusStatus

- Kind: method
- Signature: (cls, arenaUniqueID, reusable, hasPremiumPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "arenaUniqueID", 
      "reusable", 
      "hasPremiumPlus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._updateLeftCount

- Kind: method
- Signature: (cls, model, wasPremiumPlusInBattle, hasPremiumPlus, hasWotPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "wasPremiumPlusInBattle", 
      "hasPremiumPlus", 
      "hasWotPlus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier", 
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
    "filename": "scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DEFAULT_PARAMS", 
    "_EFFICIENCY_ITEM_MODEL_CLS", 
    "_PARAMETERS", 
    "_VALUE_EXTRACTORS", 
    "_VALUE_TYPES", 
    "_createParameterModel", 
    "_getParameterList", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._createParameterModel

- Kind: method
- Signature: (cls, parameter, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "parameter", 
      "vehicleInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_efficiency.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._getParameterList

- Kind: method
- Signature: (cls, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_efficiency.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_efficiency.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AVAILABLE_REWARDS", 
    "_ITEM_MODEL_CLS", 
    "_REWARDS_TO_CONDITION_MAP", 
    "_REWARD_GETTERS", 
    "_getAllRewardValues", 
    "_getShownRewards", 
    "_hasFines", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getAllRewardValues

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_rewards.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getShownRewards

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_rewards.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._hasFines

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_rewards.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_rewards.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.SortingOrder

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

### fun_random.gui.battle_results.packers.fun_packers.StatsValueType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FLOAT", 
    "INTEGER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.TeamStats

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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._getAlternativeSortingParams

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats", 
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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats", 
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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packShownColumns

- Kind: method
- Signature: (cls, columnsModel, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats", 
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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats", 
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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packTeam

- Kind: method
- Signature: (cls, teamModel, teamData, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats", 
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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats", 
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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats", 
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

### fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes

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

### fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes", 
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

### fun_random.gui.battle_results.packers.fun_packers.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.battle_results.packers.fun_packers.getEventID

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.getLeftAdditionalBonus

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalCreditsToShow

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
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalCrystalsToShow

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
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalFreeXPToShow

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
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalGoldToShow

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalTMenXPToShow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "reusable", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalXPToShow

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
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.isAdditionalXpBonusAvailable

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_packers.isCreditsShown

- Kind: function
- Signature: (value, hasFines, _, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "hasFines", 
      "_", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.isCrystalShown

- Kind: function
- Signature: (value, hasFines, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "hasFines", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.isFreeXpShown

- Kind: function
- Signature: (value, hasFines, rewardValues, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "hasFines", 
      "rewardValues", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.isFunAddXpBonusStatusAcceptable

- Kind: function
- Signature: (status, reusable, hasPremiumPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "status", 
      "reusable", 
      "hasPremiumPlus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.isGoldShown

- Kind: function
- Signature: (value, hasFines, rewardValues, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "hasFines", 
      "rewardValues", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.packers.fun_packers.isTmenXpShown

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.packers.fun_packers.isXpShown

- Kind: function
- Signature: (value, hasFines, _, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "hasFines", 
      "_", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 55, 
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

- fun_random.gui.battle_results.packers.fun_packers.BattleInfo — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getFinishReasonResource (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getWinStatus (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.BattleInfo._packTeamResult (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.BattleInfo.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.BattleInfo — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunBattleType — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunBattleType._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunBattleType — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunEfficiencyParameterCount — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDatabaseID (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatistics (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatisticsType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getEfficiencyValuesType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getIsPersonal (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getPlayerIndex (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getSquadIndex (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserNamesType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserStatusType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getVehicleType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDatabaseID (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDetailedStatistics (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setIsPersonal (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setPlayerIndex (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setSquadIndex (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.efficiencyValues (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.userNames (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.userStatus (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — DECLARES_PROPERTY → fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.vehicle (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo — INHERITS → gui.battle_results.presenters.packers.battle_info.BattleInfo (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency._getParameterList (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency — INHERITS → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards — INHERITS → gui.battle_results.presenters.packers.personal_rewards.PersonalRewards (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._getXpAdditionalBonusStatus (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._updateLeftCount (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus — INHERITS → gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.reward_item_model.RewardItemModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats._packEfficiency (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats — INHERITS → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParameters (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParametersType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.setParameters (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getParamValueType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getValue (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setParamValueType (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setValue (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._getXpAdditionalBonusStatus (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._updateLeftCount (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.updateModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._createParameterModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._getParameterList (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getAllRewardValues (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getShownRewards (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._hasFines (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.PersonalRewards.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.PersonalRewards — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.SortingOrder — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.StatsValueType — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.TeamStats._getAlternativeSortingParams (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.TeamStats._packEfficiency (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.TeamStats._packShownColumns (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.TeamStats._packSortingParams (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.TeamStats._packTeam (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.TeamStats.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats — DECLARES_METHOD → fun_random.gui.battle_results.packers.fun_packers.TeamStats.packPlayer (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_packers.TeamStats — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_packers — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.battle_results.packers.fun_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:12Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 112 relationships.
