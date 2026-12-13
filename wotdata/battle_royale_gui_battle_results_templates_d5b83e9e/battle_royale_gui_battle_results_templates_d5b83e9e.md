# battle_royale.gui.battle_results.templates runtime API

- Module: battle_royale.gui.battle_results.templates
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:38Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_results.templates

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BR_COMMON_STATS_BLOCK", 
    "BR_PERSONAL_STATS_BLOCK", 
    "BR_TEAM_STATS_BLOCK", 
    "BR_TOTAL_VO_META", 
    "R", 
    "TEAM_ITEM_VO_META", 
    "_BATTLE_PASS_VO_META", 
    "_COMMON_VO_META", 
    "_DAILY_BONUS_FACTOR_VO_META", 
    "_FINANCIAL_BLOCK_VO_META", 
    "_FINANCIAL_PREM_BLOCK_VO_META", 
    "_PERSONAL_PLAYER_NAME_VO_META", 
    "_PERSONAL_VEHICLE_VO_META", 
    "_PERSONAL_VO_META", 
    "_RECORD", 
    "_REWARDS_VO_META", 
    "_STAT_ITEM_VO_META", 
    "_VEHICLE_STATUS_BLOCK_VO_META", 
    "absolute_import", 
    "base", 
    "components"
  ]
}

### battle_royale.gui.battle_results.templates._RECORD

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

- battle_royale.gui.battle_results.templates._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.templates — IMPORTS → battle_royale.gui.battle_results.components (Runtime module namespace reference)
- battle_royale.gui.battle_results.templates — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:52Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 3 relationships.
