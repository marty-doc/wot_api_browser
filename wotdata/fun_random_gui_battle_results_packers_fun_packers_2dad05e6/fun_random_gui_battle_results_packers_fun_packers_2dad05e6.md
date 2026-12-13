# fun_random.gui.battle_results.packers.fun_packers runtime API

- Module: fun_random.gui.battle_results.packers.fun_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:03Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.packers.fun_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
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
  "attribute_count": 6, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo"
}

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo._getWinStatus

- Kind: method
- Signature: (cls, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo"
}

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo._packTeamResult

- Kind: method
- Signature: (cls, model, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo"
}

### fun_random.gui.battle_results.packers.fun_packers.BattleInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.BattleInfo"
}

### fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.EfficiencyParamConstants"
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

### fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunAssetPacksMixin"
}

### fun_random.gui.battle_results.packers.fun_packers.FunBattleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunBattleType"
}

### fun_random.gui.battle_results.packers.fun_packers.FunEfficiencyParameterCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 24, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getDetailedStatisticsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getEfficiencyValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getIsPersonal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getSquadIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserNamesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getUserStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setDetailedStatistics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setIsPersonal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setPlayerIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel.setSquadIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunPlayerModel"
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
  "attribute_count": 4, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomBattleInfo"
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalEfficiency"
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPersonalRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 4, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus"
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus._updateLeftCount

- Kind: method
- Signature: (cls, model, wasPremiumPlusInBattle, hasPremiumPlus, hasWotPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomPremiumPlus"
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomRewardItemModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunRandomTeamStats"
}

### fun_random.gui.battle_results.packers.fun_packers.FunRewardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "attribute_count": 8, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParameters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.getParametersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel.setParameters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getParamValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setParamValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunStatsEfficiencyParamModel"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.FunSubModesWatcher"
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier"
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier._updateLeftCount

- Kind: method
- Signature: (cls, model, wasPremiumPlusInBattle, hasPremiumPlus, hasWotPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier"
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier"
}

### fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.ManageableXpMultiplier"
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency"
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency._getParameterList

- Kind: method
- Signature: (cls, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency"
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalEfficiency"
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._getShownRewards

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards._hasFines

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

### fun_random.gui.battle_results.packers.fun_packers.PersonalRewards.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.PersonalRewards"
}

### fun_random.gui.battle_results.packers.fun_packers.SortingOrder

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

### fun_random.gui.battle_results.packers.fun_packers.StatsValueType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._getAlternativeSortingParams

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packShownColumns

- Kind: method
- Signature: (cls, columnsModel, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

### fun_random.gui.battle_results.packers.fun_packers.TeamStats._packTeam

- Kind: method
- Signature: (cls, teamModel, teamData, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

### fun_random.gui.battle_results.packers.fun_packers.TeamStats.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

### fun_random.gui.battle_results.packers.fun_packers.TeamStats.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStats"
}

### fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "fun_random.gui.battle_results.packers.fun_packers.TeamStatsColumnTypes"
}

### fun_random.gui.battle_results.packers.fun_packers.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.getLeftAdditionalBonus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalCreditsToShow

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalCrystalsToShow

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalFreeXPToShow

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalGoldToShow

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalTMenXPToShow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.getTotalXPToShow

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.isAdditionalXpBonusAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.isCreditsShown

- Kind: function
- Signature: (value, hasFines, _, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.isCrystalShown

- Kind: function
- Signature: (value, hasFines, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.isFreeXpShown

- Kind: function
- Signature: (value, hasFines, rewardValues, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.isFunAddXpBonusStatusAcceptable

- Kind: function
- Signature: (status, reusable, hasPremiumPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.isGoldShown

- Kind: function
- Signature: (value, hasFines, rewardValues, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.isTmenXpShown

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.battle_results.packers.fun_packers.isXpShown

- Kind: function
- Signature: (value, hasFines, _, reusable)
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

- 2026-12-12T22:41:03Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 112 relationships.
