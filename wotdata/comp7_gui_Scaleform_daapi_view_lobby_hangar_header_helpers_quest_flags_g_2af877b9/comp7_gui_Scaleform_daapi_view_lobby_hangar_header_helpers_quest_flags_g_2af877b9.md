# comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:04Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BaseQuestFlagsGetter", 
    "Comp7QuestFlagsGetter", 
    "Comp7TournamentQuestFlagsGetter", 
    "QuestFlagTypes", 
    "absolute_import"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ALL_QUEST_FLAGS", 
    "_BaseQuestFlagsGetter__getAllQuestFlags", 
    "_SUPPORTED_FLAGS", 
    "_isQuestFlagsVisible", 
    "getVO", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._isQuestFlagsVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questType", 
      "questID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.Comp7QuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.Comp7TournamentQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.QuestFlagTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COMP7"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._isQuestFlagsVisible (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.getVO (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.showQuestsInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.Comp7QuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.Comp7TournamentQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.QuestFlagTypes — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:04Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
