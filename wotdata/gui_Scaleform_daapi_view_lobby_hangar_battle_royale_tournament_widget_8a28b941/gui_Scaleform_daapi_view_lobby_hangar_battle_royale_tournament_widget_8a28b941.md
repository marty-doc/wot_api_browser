# gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:07Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleRoyaleTournamentHangarWidget", 
    "BattleRoyaleTournamentWidgetMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget.BattleRoyaleTournamentHangarWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleRoyaleTournamentWidgetMeta.BattleRoyaleTournamentWidgetMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget.BattleRoyaleTournamentWidgetMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setTitleS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget.BattleRoyaleTournamentWidgetMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget.BattleRoyaleTournamentWidgetMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget.BattleRoyaleTournamentHangarWidget — INHERITS → gui.Scaleform.daapi.view.meta.BattleRoyaleTournamentWidgetMeta.BattleRoyaleTournamentWidgetMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget.BattleRoyaleTournamentWidgetMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget.BattleRoyaleTournamentWidgetMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.battle_royale_tournament_widget.BattleRoyaleTournamentWidgetMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:07Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
