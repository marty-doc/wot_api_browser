# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:59Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setEnabledS

- Kind: method
- Signature: (self, id, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setSelectedS

- Kind: method
- Signature: (self, id, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setTooltipsS

- Kind: method
- Signature: (self, tooltips)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.showGroup

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.showGroup

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup"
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

- 2026-12-13T12:26:59Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
