# gui.battle_results.templates.fortification runtime API

- Module: gui.battle_results.templates.fortification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:42Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gui.battle_results.templates.fortification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "STRONGHOLD_BATTLE_COMMON_STATS_BLOCK", 
    "STRONGHOLD_PERSONAL_STATS_BLOCK", 
    "STRONGHOLD_TEAMS_STATS_BLOCK", 
    "STRONGHOLD_TEAM_ITEM_VO_META", 
    "STRONGHOLD_VEHICLE_STATS_BLOCK_VO_META", 
    "_RECORD", 
    "base", 
    "common", 
    "regular", 
    "style", 
    "vehicles"
  ]
}

### gui.battle_results.templates.fortification._RECORD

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.templates.fortification._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.templates.fortification — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.templates.fortification — IMPORTS → gui.battle_results.components.common (Runtime module namespace reference)
- gui.battle_results.templates.fortification — IMPORTS → gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.templates.fortification — IMPORTS → gui.battle_results.components.vehicles (Runtime module namespace reference)
- gui.battle_results.templates.fortification — IMPORTS → gui.battle_results.templates.regular (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:27Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 6 relationships.
