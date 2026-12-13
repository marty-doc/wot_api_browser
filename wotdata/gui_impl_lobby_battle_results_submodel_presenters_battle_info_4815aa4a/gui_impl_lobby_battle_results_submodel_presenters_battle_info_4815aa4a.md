# gui.impl.lobby.battle_results.submodel_presenters.battle_info runtime API

- Module: gui.impl.lobby.battle_results.submodel_presenters.battle_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:17Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.submodel_presenters.battle_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleInfoSubPresenter", 
    "BattleResultsSubPresenter", 
    "PLAYER_TEAM_RESULT", 
    "RandomBattleInfoModel", 
    "_RECORD", 
    "getArenaNameStr", 
    "getRegularFinishResultResource", 
    "typing"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getArenaGuiType", 
    "getCommendationsReceived", 
    "getFinishReason", 
    "getFinishReasonClarification", 
    "setArenaGuiType", 
    "setCommendationsReceived", 
    "setFinishReason", 
    "setFinishReasonClarification"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.battle_info_model.BattleInfoModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getCommendationsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReasonClarification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setArenaGuiType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setCommendationsReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReasonClarification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.getArenaNameStr

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.getRegularFinishResultResource

- Kind: function
- Signature: (finishReason, teamResult)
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

- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.PLAYER_TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getArenaGuiType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getCommendationsReceived (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReason (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReasonClarification (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setArenaGuiType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setCommendationsReceived (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReason (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReasonClarification (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.battle_info_model.BattleInfoModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.battle_info — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:24Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 26 relationships.
