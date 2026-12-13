# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:42Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 4, 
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
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.getIsLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel.setIsLeave

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoModel"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter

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
    "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7LightBattleInfoSubPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_info.checkIfDeserter

- Kind: function
- Signature: (reusable, fairplayViolation)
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

- 2026-12-12T22:39:42Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
