# gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget runtime API

- Module: gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:04Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IBattleResultsComponent", 
    "IBattleResultsService", 
    "PLAYER_SATISFACTION_RATING", 
    "PlayerSatisfactionWidget", 
    "PlayerSatisfactionWidgetMeta", 
    "RatingEnum", 
    "_CHOICE_TO_RATING_MAP", 
    "_RATING_TO_CHOICE_MAP", 
    "_logger", 
    "dependency", 
    "logging"
  ]
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setArenaUniqueID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent.setArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService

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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService", 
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

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PLAYER_SATISFACTION_RATING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PlayerSatisfactionWidget__battleResults", 
    "selectedChoice", 
    "setArenaUniqueID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PlayerSatisfactionWidgetMeta.PlayerSatisfactionWidgetMeta", 
    "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent"
  ]
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget.selectedChoice

- Kind: method
- Signature: (self, choice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_satisfaction_rating/player_satisfaction_widget.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget.setArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_satisfaction_rating/player_satisfaction_widget.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setInitDataS", 
    "selectedChoice"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta.as_setInitDataS

- Kind: method
- Signature: (self, choices, feedbackStrings, selectedChoice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "choices", 
      "feedbackStrings", 
      "selectedChoice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayerSatisfactionWidgetMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta.selectedChoice

- Kind: method
- Signature: (self, choice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayerSatisfactionWidgetMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.RatingEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent.setArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PLAYER_SATISFACTION_RATING — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta.as_setInitDataS (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta.selectedChoice (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget.selectedChoice (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget — DECLARES_METHOD → gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget.setArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget — INHERITS → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget — INHERITS → gui.Scaleform.daapi.view.meta.PlayerSatisfactionWidgetMeta.PlayerSatisfactionWidgetMeta (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.RatingEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:04Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 35 relationships.
