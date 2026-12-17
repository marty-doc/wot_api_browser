# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:06Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BattleInfoSubPresenter", 
    "Comp7LightBattleInfoModel", 
    "Comp7LightBattleInfoSubPresenter", 
    "FairplayViolations", 
    "absolute_import", 
    "checkIfDeserter", 
    "typing"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_info.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_info.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsLeave", 
    "setIsLeave"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.random.random_battle_info_model.RandomBattleInfoModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_battle_info_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.getIsLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_battle_info_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.setIsLeave

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/battle_results/comp7_light_battle_info_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationType

- Kind: method
- Signature: (cls, violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "violationName", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.checkIfDeserter

- Kind: function
- Signature: (reusable, fairplayViolation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "fairplayViolation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 15, 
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

- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.getIsLeave (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.setIsLeave (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.random.random_battle_info_model.RandomBattleInfoModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter — INHERITS → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:06Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
