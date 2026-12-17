# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:05Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AwardGroupsMeta", 
    "Event", 
    "EventBoardsAwardGroup", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "as_setEnabledS", 
    "as_setSelectedS", 
    "as_setTooltipsS", 
    "showGroup"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setDataS

- Kind: method
- Signature: (self, groups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groups"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AwardGroupsMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setEnabledS

- Kind: method
- Signature: (self, id, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AwardGroupsMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setSelectedS

- Kind: method
- Signature: (self, id, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AwardGroupsMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setTooltipsS

- Kind: method
- Signature: (self, tooltips)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltips"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AwardGroupsMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.showGroup

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AwardGroupsMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "setActiveRewardGroup", 
    "showGroup"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AwardGroupsMeta.AwardGroupsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.setActiveRewardGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_award_group.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.showGroup

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_award_group.py", 
    "first_line": 12, 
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

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setSelectedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setTooltipsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.showGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.setActiveRewardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.showGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup — INHERITS → gui.Scaleform.daapi.view.meta.AwardGroupsMeta.AwardGroupsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:05Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
