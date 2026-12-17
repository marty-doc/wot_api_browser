# fun_random.gui.battle_results runtime API

- Module: fun_random.gui.battle_results
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:10Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "FunBattleResultsSubPresenter", 
    "FunSubModeImpl", 
    "R", 
    "STATS_FUN_RANDOM_SORTING", 
    "absolute_import", 
    "economics", 
    "fun_battle_results_sub_presenter", 
    "fun_stats_controller", 
    "packers", 
    "pbs_helpers", 
    "registerBattleResultsStatsSorting", 
    "registerBattleResultsSubPresenter", 
    "sub_presenters", 
    "tooltips"
  ]
}

### fun_random.gui.battle_results.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.battle_results.FunBattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createToolTip", 
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### fun_random.gui.battle_results.FunBattleResultsSubPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.FunBattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/fun_battle_results_sub_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.FunBattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.FunBattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/fun_battle_results_sub_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.FunSubModeImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.STATS_FUN_RANDOM_SORTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.battle_results.registerBattleResultsStatsSorting

- Kind: function
- Signature: (bonusType, sortingKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusType", 
      "sortingKey"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.registerBattleResultsSubPresenter

- Kind: function
- Signature: (subModeImpl, subPresenterCls, viewCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "subModeImpl", 
      "subPresenterCls", 
      "viewCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 43, 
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

- fun_random.gui.battle_results.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random.gui.battle_results.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.battle_results.FunBattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.FunBattleResultsSubPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.battle_results.FunBattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.FunBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.FunBattleResultsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.FunSubModeImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results — IMPORTS → fun_random.gui.battle_results.economics (Runtime module namespace reference)
- fun_random.gui.battle_results — IMPORTS → fun_random.gui.battle_results.fun_battle_results_sub_presenter (Runtime module namespace reference)
- fun_random.gui.battle_results — IMPORTS → fun_random.gui.battle_results.fun_stats_controller (Runtime module namespace reference)
- fun_random.gui.battle_results — IMPORTS → fun_random.gui.battle_results.packers (Runtime module namespace reference)
- fun_random.gui.battle_results — IMPORTS → fun_random.gui.battle_results.pbs_helpers (Runtime module namespace reference)
- fun_random.gui.battle_results — IMPORTS → fun_random.gui.battle_results.sub_presenters (Runtime module namespace reference)
- fun_random.gui.battle_results — IMPORTS → fun_random.gui.battle_results.tooltips (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:10Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 13 relationships.
