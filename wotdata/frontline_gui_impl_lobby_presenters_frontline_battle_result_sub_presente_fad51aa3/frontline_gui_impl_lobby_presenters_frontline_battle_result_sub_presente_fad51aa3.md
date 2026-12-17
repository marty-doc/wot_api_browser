# frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter runtime API

- Module: frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:24Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleResultsSubPresenter", 
    "FrontlineBattleAchievementsSubPresenter", 
    "FrontlineBattleEfficiencySubPresenter", 
    "FrontlineBattleInfoSubPresenter", 
    "FrontlineBattleResultsSubPresenter", 
    "FrontlineFinancialReportSubPresenter", 
    "FrontlineTeamStatisticsSubPresenter", 
    "PostBattleResultsViewModel", 
    "absolute_import", 
    "typing"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter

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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_achievements.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_achievements.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_achievements.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FrontlineBattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_FrontlineBattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter._FrontlineBattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_efficiency.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter._FrontlineBattleEfficiencySubPresenter__packDetailedPersonalInfo

- Kind: method
- Signature: (self, model, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_efficiency.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_efficiency.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_efficiency.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_efficiency.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter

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
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_info.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/battle_info.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter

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

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_battle_result_sub_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getVehBattleResultsModel", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.getVehBattleResultsModel

- Kind: method
- Signature: (self, vehicle, battleResults, vehIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "battleResults", 
      "vehIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FrontlineTeamStatisticsSubPresenter__connectionMgr", 
    "_FrontlineTeamStatisticsSubPresenter__getContextMenuArgs", 
    "_FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__getContextMenuArgs

- Kind: method
- Signature: (self, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/post_battle_results_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter._FrontlineBattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter._FrontlineBattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.getVehBattleResultsModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getAchievements (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getRouterType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.setAchievements (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.battleInfo (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.financialReport (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.router (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.teamStats (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:24Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 56 relationships.
