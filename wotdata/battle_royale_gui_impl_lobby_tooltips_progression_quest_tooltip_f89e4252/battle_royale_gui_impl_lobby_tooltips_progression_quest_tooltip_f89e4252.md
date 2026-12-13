# battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip runtime API

- Module: battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:47Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseQuestTooltip", 
    "BattleRoyaleProgressionQuestTooltip", 
    "DailyQuestUIDataPacker", 
    "IBattleRoyaleController", 
    "R", 
    "ViewSettings", 
    "WidgetQuestModel", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getBonusPacker", 
    "packMissionItem", 
    "packQuestBonuses"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getRewardsSortKey", 
    "_getSettings", 
    "_itemsCache", 
    "_onLoading", 
    "_packBonuses", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._packBonuses

- Kind: method
- Signature: (self, model, data, bonusPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleRoyaleProgressionQuestTooltip__battleRoyale", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_resolveQuestIcon", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker._resolveQuestIcon

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getCommonConditionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getMissionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getSpecialConditionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setCommonConditionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setCountdown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setMissionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setSpecialConditionIds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.getBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.packMissionItem

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.packQuestBonuses

- Kind: function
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

- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._getSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._packBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._getSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip — INHERITS → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker._resolveQuestIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getCountdown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getMissionType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setCountdown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setMissionType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:05Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 75 relationships.
