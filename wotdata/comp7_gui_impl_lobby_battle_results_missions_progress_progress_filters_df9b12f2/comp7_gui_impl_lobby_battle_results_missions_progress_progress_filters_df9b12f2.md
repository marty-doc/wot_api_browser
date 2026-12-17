# comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters runtime API

- Module: comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:56:36Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Comp7QuestType", 
    "Comp7VehicleProgressHelper", 
    "IComp7WeeklyQuestsController", 
    "_getComp7StyleProgressionQuestIDs", 
    "absolute_import", 
    "commonBattleQuestsProgressFilter", 
    "comp7CommonBattleQuestsProgressFilter", 
    "comp7CustomizationQuestsProgressFilter", 
    "comp7VehicleProgressFilter", 
    "comp7WeeklyQuestsProgressFilter", 
    "dependency", 
    "findFirst", 
    "getComp7ProgressionStyle", 
    "getComp7QuestType", 
    "isComp7Quest", 
    "isQuestCompleted", 
    "packQuestProgressData", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7VehicleProgressHelper__comp7Ctrl", 
    "_getAvgVehicleXp"
  ], 
  "bases": [
    "gui.battle_results.progress.research.VehicleProgressHelper"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper._getAvgVehicleXp

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/research.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters._getComp7StyleProgressionQuestIDs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_filters.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.commonBattleQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "allCommonQuests"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/progress/progress_filters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7CommonBattleQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "allCommonQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_filters.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7CustomizationQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "allCommonQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_filters.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7VehicleProgressFilter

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_filters.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7WeeklyQuestsProgressFilter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.getComp7ProgressionStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.getComp7QuestType

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_quest_helpers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.isComp7Quest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "qID", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_quest_helpers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.isQuestCompleted

- Kind: function
- Signature: (_, pPrev, pCur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "pPrev", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/progress/progress_helpers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.packQuestProgressData

- Kind: function
- Signature: (qID, allCommonQuests, qProgress, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "qID", 
      "allCommonQuests", 
      "qProgress", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/progress/progress_helpers.py", 
    "first_line": 108, 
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

- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper — INHERITS → gui.battle_results.progress.research.VehicleProgressHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:56:36Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 8 relationships.
