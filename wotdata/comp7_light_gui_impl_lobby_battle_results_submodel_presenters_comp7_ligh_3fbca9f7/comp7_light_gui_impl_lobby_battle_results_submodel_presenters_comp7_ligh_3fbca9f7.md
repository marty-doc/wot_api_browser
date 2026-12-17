# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:06Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleResultsSubPresenter", 
    "Comp7LightBattleEfficiencySubPresenter", 
    "Comp7LightBattleInfoSubPresenter", 
    "Comp7LightBattleResultsSubPresenter", 
    "Comp7LightBattleResultsViewModel", 
    "Comp7LightFinancialReportSubPresenter", 
    "Comp7LightTeamStatisticsSubPresenter", 
    "ManageableBonusSubPresenter", 
    "absolute_import", 
    "typing"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Kind: method
- Signature: (self, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo", 
    "_Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo

- Kind: method
- Signature: (self, model, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_info.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_info.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/comp7_light_sub_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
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
    "getRouterType", 
    "getScheduleInfoType", 
    "getTeamStatsType", 
    "getWarningType", 
    "onClose", 
    "onOpenMissions", 
    "router", 
    "scheduleInfo", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "setWarningType", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.additionalBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.baseCaptureInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAdditionalBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getPathToPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getPathToPluginsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getWarningType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setPathToPlugins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setWarningType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/comp7_light_battle_results_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7LightTeamStatisticsSubPresenter__connectionMgr", 
    "_Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs", 
    "_Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs

- Kind: method
- Signature: (self, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._onShowDetails

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter", 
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

- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter — INHERITS → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.router (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter — INHERITS → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._onShowDetails (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:06Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 78 relationships.
