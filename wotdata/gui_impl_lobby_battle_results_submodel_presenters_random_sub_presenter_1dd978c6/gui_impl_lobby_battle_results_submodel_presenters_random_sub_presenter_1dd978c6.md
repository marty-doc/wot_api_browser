# gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter runtime API

- Module: gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:18Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleEfficiencySubPresenter", 
    "BattleInfoSubPresenter", 
    "BattleResultsSubPresenter", 
    "FinancialReportSubPresenter", 
    "ManageableBonusSubPresenter", 
    "PlayerSatisfactionSubPresenter", 
    "RandomBattleResultsSubPresenter", 
    "RandomBattleResultsViewModel", 
    "TeamStatisticsSubPresenter", 
    "typing"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleAchievementsSubPresenter__setAchievementsResults", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Kind: method
- Signature: (self, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleEfficiencySubPresenter__packBaseCaptureInfo", 
    "_BattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_BattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packBaseCaptureInfo

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalInfo

- Kind: method
- Signature: (self, model, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ManageableBonusSubPresenter__gameSession", 
    "_ManageableBonusSubPresenter__itemsCache", 
    "_ManageableBonusSubPresenter__lobbyContext", 
    "_ManageableBonusSubPresenter__onLocalStorageUpdated", 
    "_ManageableBonusSubPresenter__onPremiumStatusChanged", 
    "_ManageableBonusSubPresenter__onServerSettingsChanged", 
    "_ManageableBonusSubPresenter__onWotPlusChanged", 
    "_ManageableBonusSubPresenter__onXpBonusApplied", 
    "_ManageableBonusSubPresenter__onXpBonusStatusChanged", 
    "_ManageableBonusSubPresenter__wotPlusController", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_onShowDetails", 
    "arenaUniqueID", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._onShowDetails

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PlayerSatisfactionSubPresenter__battleResults", 
    "_getEvents", 
    "arenaUniqueId", 
    "getViewModelType", 
    "packBattleResults", 
    "selectedChoice", 
    "viewModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.arenaUniqueId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.selectedChoice

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "FINANCIAL_REPORT", 
    "OVERVIEW", 
    "PROGRESSION", 
    "TEAMS_STATISTICS", 
    "_initialize", 
    "additionalBonus", 
    "baseCaptureInfo", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getAdditionalBonusType", 
    "getBaseCaptureInfoType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getPathToPlugins", 
    "getPathToPluginsType", 
    "getPlayerSatisfactionType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "onOpenMissions", 
    "playerSatisfaction", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.additionalBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.baseCaptureInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAdditionalBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getBaseCaptureInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPathToPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPathToPluginsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPlayerSatisfactionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.playerSatisfaction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setPathToPlugins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TeamStatisticsSubPresenter__connectionMgr", 
    "_TeamStatisticsSubPresenter__getContextMenuArgs", 
    "_TeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._TeamStatisticsSubPresenter__getContextMenuArgs

- Kind: method
- Signature: (self, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._TeamStatisticsSubPresenter__onTeamStatsSorted

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packBaseCaptureInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._onShowDetails (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.selectedChoice (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.arenaUniqueId (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPlayerSatisfactionType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.battleInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.financialReport (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.playerSatisfaction (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.router (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.teamStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._TeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._TeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:30Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 87 relationships.
