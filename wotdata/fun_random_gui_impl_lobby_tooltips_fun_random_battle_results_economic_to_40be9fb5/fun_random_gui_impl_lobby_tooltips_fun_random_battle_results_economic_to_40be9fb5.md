# fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view runtime API

- Module: fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:01Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FunEarnedCurrencyTooltipsPacker", 
    "FunRandomBattleResultsEconomicTooltipView", 
    "FunRandomEconomicTooltipViewModel", 
    "IBattleResultsService", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunEarnedCurrencyTooltipsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CURRENCY_VALUES_PACKERS", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunEarnedCurrencyTooltipsPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunEarnedCurrencyTooltipsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/tooltips/earned_currency_tooltips.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunRandomBattleResultsEconomicTooltipView__battleResults", 
    "_FunRandomBattleResultsEconomicTooltipView__invalidateAll", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView._FunRandomBattleResultsEconomicTooltipView__invalidateAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_battle_results_economic_tooltip_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_battle_results_economic_tooltip_view.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getCurrencyType", 
    "getPremiumAdvertising", 
    "setCurrencyType", 
    "setPremiumAdvertising"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.financial_details_model.FinancialDetailsModel"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/tooltips/fun_random_economic_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/tooltips/fun_random_economic_tooltip_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel.getPremiumAdvertising

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/tooltips/fun_random_economic_tooltip_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/tooltips/fun_random_economic_tooltip_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel.setPremiumAdvertising

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/tooltips/fun_random_economic_tooltip_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "iconType", 
      "sortDirection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunEarnedCurrencyTooltipsPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunEarnedCurrencyTooltipsPacker.packTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunEarnedCurrencyTooltipsPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView._FunRandomBattleResultsEconomicTooltipView__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView.arenaUniqueID (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomBattleResultsEconomicTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel.getCurrencyType (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel.getPremiumAdvertising (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel.setCurrencyType (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel.setPremiumAdvertising (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.FunRandomEconomicTooltipViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.financial_details_model.FinancialDetailsModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.postResult (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.requestResults (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.model (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_economic_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:01Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 59 relationships.
