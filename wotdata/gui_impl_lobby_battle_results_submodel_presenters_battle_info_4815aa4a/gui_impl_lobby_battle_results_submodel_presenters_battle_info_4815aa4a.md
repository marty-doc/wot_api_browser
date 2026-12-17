# gui.impl.lobby.battle_results.submodel_presenters.battle_info runtime API

- Module: gui.impl.lobby.battle_results.submodel_presenters.battle_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:59Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.submodel_presenters.battle_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 2, 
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
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleResultsSubPresenter", 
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

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 9, 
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
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getCommendationsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.getFinishReasonClarification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setArenaGuiType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setCommendationsReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel.setFinishReasonClarification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.battle_info.RandomBattleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.submodel_presenters.battle_info.getRegularFinishResultResource

- Kind: function
- Signature: (finishReason, teamResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "finishReason", 
      "teamResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 62, 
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

- 2026-12-17T12:18:59Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 26 relationships.
