# gui.battle_results.templates.ranked_battles runtime API

- Module: gui.battle_results.templates.ranked_battles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:42Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.battle_results.templates.ranked_battles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "R", 
    "RANKED_COMMON_STATS_BLOCK", 
    "RANKED_ENABLE_ANIMATION_BLOCK", 
    "RANKED_PERSONAL_STATS_BLOCK", 
    "RANKED_RESULTS_BLOCK", 
    "RANKED_RESULTS_STATE_BLOCK", 
    "RANKED_RESULTS_STATUS_BLOCK", 
    "RANKED_RESULTS_TEAMS_STATS_BLOCK", 
    "RANKED_SHOW_WIDGET_BLOCK", 
    "RANKED_TEAMS_STATS_BLOCK", 
    "RANKED_VEHICLE_STATS_BLOCK_VO_META", 
    "_RANKED_RESULTS_LIST_ITEM_VO_META", 
    "_RANKED_RESULTS_TEAMS_VO_META", 
    "_RANKED_RESULTS_TEAM_DATA_VO_META", 
    "_RANKED_RESULTS_TEAM_PART_DATA_VO_META", 
    "_RANK_COMMON_VO_META", 
    "_RECORD", 
    "backport", 
    "base", 
    "ranked", 
    "regular", 
    "style", 
    "text_styles", 
    "vehicles"
  ]
}

### gui.battle_results.templates.ranked_battles.RANKED_ENABLE_ANIMATION_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsEnableAnimation"
}

### gui.battle_results.templates.ranked_battles.RANKED_RESULTS_STATE_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsStateBlock"
}

### gui.battle_results.templates.ranked_battles.RANKED_RESULTS_STATUS_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsStatusBlock"
}

### gui.battle_results.templates.ranked_battles.RANKED_SHOW_WIDGET_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation"
}

### gui.battle_results.templates.ranked_battles._RECORD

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

- gui.battle_results.templates.ranked_battles._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.templates.ranked_battles — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.ranked.RankedResultsEnableAnimation (Instance found in module global namespace)
- gui.battle_results.templates.ranked_battles — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation (Instance found in module global namespace)
- gui.battle_results.templates.ranked_battles — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.ranked.RankedResultsStateBlock (Instance found in module global namespace)
- gui.battle_results.templates.ranked_battles — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.ranked.RankedResultsStatusBlock (Instance found in module global namespace)
- gui.battle_results.templates.ranked_battles — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles — IMPORTS → gui.battle_results.components.ranked (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles — IMPORTS → gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles — IMPORTS → gui.battle_results.components.vehicles (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles — IMPORTS → gui.battle_results.templates.regular (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:29Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 12 relationships.
