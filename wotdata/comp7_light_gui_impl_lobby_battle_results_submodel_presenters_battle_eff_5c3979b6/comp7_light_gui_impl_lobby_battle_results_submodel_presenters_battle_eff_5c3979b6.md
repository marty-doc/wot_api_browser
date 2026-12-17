# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:05Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleResultsCriticalDamageTooltipView", 
    "BattleResultsStatsTooltipView", 
    "BattleResultsSubPresenter", 
    "Comp7LightBattleEfficiencySubPresenter", 
    "Comp7LightBattleResultsViewModel", 
    "DetailedPersonalEfficiencyItemModel", 
    "DetailedPersonalEfficiencyModel", 
    "R", 
    "absolute_import", 
    "getEfficiencyParametersToPropertiesMap", 
    "getEnemies", 
    "typing"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleResultsCriticalDamageTooltipView__packContent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent

- Kind: method
- Signature: (view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "view"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/wrappers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/battle_efficiency_tooltips_views.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleResultsStatsTooltipView__packContent", 
    "_TOOLTIPS_PACKER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent

- Kind: method
- Signature: (view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "view"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/wrappers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/battle_efficiency_tooltips_views.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Kind: method
- Signature: (self, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo

- Kind: method
- Signature: (self, model, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.additionalBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.baseCaptureInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAdditionalBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getPathToPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getPathToPluginsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getWarningType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setPathToPlugins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setWarningType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "KILLED", 
    "NO_DAMAGE_DIRECT_HITS_RECIEVEVD", 
    "PIERCINGS", 
    "RICKOCHETS_RECEIVED", 
    "SPOTTED", 
    "STUN", 
    "STUN_COUNT", 
    "_initialize", 
    "getParamType", 
    "getValue", 
    "setParamType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getParamType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setParamType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getDatabaseID", 
    "getPersonalEfficiencyItems", 
    "getPersonalEfficiencyItemsType", 
    "getUserName", 
    "setDatabaseID", 
    "setPersonalEfficiencyItems", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setPersonalEfficiencyItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.getEfficiencyParametersToPropertiesMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.getEnemies

- Kind: function
- Signature: (reusable, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 93, 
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

- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView.arenaUniqueID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView.arenaUniqueID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.router (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getParamType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setParamType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getDatabaseID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItems (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItemsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getUserName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setDatabaseID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setPersonalEfficiencyItems (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setUserName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:05Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 68 relationships.
