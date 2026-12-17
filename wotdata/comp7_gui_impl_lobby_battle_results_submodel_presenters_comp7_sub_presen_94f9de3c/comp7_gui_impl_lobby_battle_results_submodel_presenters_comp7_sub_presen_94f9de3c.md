# comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter runtime API

- Module: comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:56:46Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleResultsSubPresenter", 
    "Comp7BattleEfficiencySubPresenter", 
    "Comp7BattleInfoSubPresenter", 
    "Comp7BattleResultsSubPresenter", 
    "Comp7BattleResultsViewModel", 
    "Comp7FinancialReportSubPresenter", 
    "Comp7ProgressionSubPresenter", 
    "Comp7TeamStatisticsSubPresenter", 
    "Comp7VehicleBanSubPresenter", 
    "ManageableBonusSubPresenter", 
    "absolute_import", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Kind: method
- Signature: (self, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievement"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_achievements.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_achievements.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_achievements.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_achievements.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subPacker"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subPacker"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7BattleEfficiencySubPresenter__comp7Controller", 
    "_Comp7BattleEfficiencySubPresenter__itemsCache", 
    "_Comp7BattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_Comp7BattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "_Comp7BattleEfficiencySubPresenter__packVehicleSummarizeEfficiency", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packDetailedPersonalInfo

- Kind: method
- Signature: (self, model, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packVehicleSummarizeEfficiency

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_info.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/battle_info.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_sub_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "FINANCIAL_REPORT", 
    "OVERVIEW", 
    "PROGRESSION", 
    "TEAMS_STATISTICS", 
    "_initialize", 
    "additionalBonus", 
    "bansModel", 
    "baseCaptureInfo", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getAdditionalBonusType", 
    "getBansModelType", 
    "getBaseCaptureInfoType", 
    "getBattleInfoType", 
    "getCurrentItemIndex", 
    "getCurrentScore", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getPathToPlugins", 
    "getPathToPluginsType", 
    "getPlayerSatisfactionType", 
    "getPreviousScore", 
    "getProgressionItems", 
    "getProgressionItemsType", 
    "getQualificationModelType", 
    "getRatingDelta", 
    "getRouterType", 
    "getScheduleInfoType", 
    "getTeamStatsType", 
    "getTopPercentage", 
    "getUnRankedBattleTypes", 
    "getUnRankedBattleTypesType", 
    "getWarningType", 
    "onClose", 
    "onOpenMissions", 
    "playerSatisfaction", 
    "qualificationModel", 
    "router", 
    "scheduleInfo", 
    "setAchievements", 
    "setCurrentItemIndex", 
    "setCurrentScore", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "setPreviousScore", 
    "setProgressionItems", 
    "setRatingDelta", 
    "setTopPercentage", 
    "setUnRankedBattleTypes", 
    "setWarningType", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.additionalBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.bansModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.baseCaptureInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAdditionalBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBansModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBaseCaptureInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getCurrentItemIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getCurrentScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPathToPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPathToPluginsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPlayerSatisfactionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPreviousScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getProgressionItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getProgressionItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getQualificationModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getRatingDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getTopPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getUnRankedBattleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getUnRankedBattleTypesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getWarningType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.playerSatisfaction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.qualificationModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setCurrentItemIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setCurrentScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setPathToPlugins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setPreviousScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setProgressionItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setRatingDelta

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setTopPercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setUnRankedBattleTypes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setWarningType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_battle_results_view_model.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packBattleResults"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7ProgressionSubPresenter__comp7Controller", 
    "_Comp7ProgressionSubPresenter__packProgressionData", 
    "_Comp7ProgressionSubPresenter__setProgressionItems", 
    "_Comp7ProgressionSubPresenter__setQualificationData", 
    "_Comp7ProgressionSubPresenter__setRankData", 
    "_Comp7ProgressionSubPresenter__setUnRankedBattleTypes", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__packProgressionData

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_progression.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setProgressionItems

- Kind: method
- Signature: (self, model, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_progression.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setQualificationData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter", 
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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setRankData

- Kind: method
- Signature: (self, model, prevRating, currentRating, ratingDelta, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "model", 
      "prevRating", 
      "currentRating", 
      "ratingDelta", 
      "rank"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_progression.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setUnRankedBattleTypes

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_progression.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_progression.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_progression.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7TeamStatisticsSubPresenter__connectionMgr", 
    "_Comp7TeamStatisticsSubPresenter__getContextMenuArgs", 
    "_Comp7TeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._Comp7TeamStatisticsSubPresenter__getContextMenuArgs

- Kind: method
- Signature: (self, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._Comp7TeamStatisticsSubPresenter__onTeamStatsSorted

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Comp7VehicleBanSubPresenter__itemsCache", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/vehicle_ban_presenter.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/vehicle_ban_presenter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._onShowDetails

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 51, 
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

- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packVehicleSummarizeEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter — INHERITS → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBansModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getCurrentItemIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPlayerSatisfactionType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPreviousScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getProgressionItemsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getRatingDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getUnRankedBattleTypesType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setCurrentItemIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setPreviousScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setRatingDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.bansModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.playerSatisfaction (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.router (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter — INHERITS → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__packProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setRankData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._Comp7TeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._Comp7TeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._onShowDetails (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:56:46Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 111 relationships.
