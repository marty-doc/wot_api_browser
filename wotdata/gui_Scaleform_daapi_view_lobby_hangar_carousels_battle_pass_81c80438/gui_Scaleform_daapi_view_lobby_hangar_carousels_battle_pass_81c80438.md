# gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:08Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BattlePassFilterConsts", 
    "carousel_data_provider", 
    "tank_carousel"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.BattlePassFilterConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FILTERS_KEYS", 
    "FILTER_KEY_COMMON", 
    "FILTER_KEY_SEASON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.BattlePassFilterConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass — IMPORTS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass — IMPORTS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:08Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 3 relationships.
