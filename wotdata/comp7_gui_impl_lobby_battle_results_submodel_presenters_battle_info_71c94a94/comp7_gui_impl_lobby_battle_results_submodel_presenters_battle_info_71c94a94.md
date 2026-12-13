# comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info runtime API

- Module: comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:46Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleInfoSubPresenter", 
    "Comp7BattleInfoModel", 
    "Comp7BattleInfoSubPresenter", 
    "FINISH_REASON", 
    "FairplayViolations", 
    "R", 
    "absolute_import", 
    "isDeserter", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel.getIsLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel.setIsLeave

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FINISH_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DAMAGE_DEALT", 
    "DRAW_RESOLVED_REASONS", 
    "FIRST_KILL", 
    "SURVIVORS_LEFT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.FINISH_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationType

- Kind: method
- Signature: (cls, violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.isDeserter

- Kind: function
- Signature: (reusable)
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

- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel.getIsLeave (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel.setIsLeave (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.random.random_battle_info_model.RandomBattleInfoModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.Comp7BattleInfoSubPresenter — INHERITS → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FINISH_REASON — INHERITS → constants.FINISH_REASON (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FINISH_REASON — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info.FairplayViolations — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.battle_info — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:59Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
