# gui.battle_results.presenters.battle_results_sub_presenter runtime API

- Module: gui.battle_results.presenters.battle_results_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:13Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.battle_results_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BattleResultsSubPresenter", 
    "IBattleResultsService", 
    "SoftException", 
    "SubModelPresenter", 
    "UnexpectedViewModelException", 
    "dependency", 
    "typing"
  ]
}

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter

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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService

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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService", 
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

### gui.battle_results.presenters.battle_results_sub_presenter.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

### gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter"
}

### gui.battle_results.presenters.battle_results_sub_presenter.UnexpectedViewModelException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.battle_results.presenters.battle_results_sub_presenter.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter.UnexpectedViewModelException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.battle_results.presenters.battle_results_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.presenters.battle_results_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:13Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 49 relationships.
