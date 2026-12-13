# gui.battle_results.templates runtime API

- Module: gui.battle_results.templates
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:42Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.battle_results.templates

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_PASS_PROGRESS_STATS_BLOCK", 
    "CLAN_TEXT_STATS_BLOCK", 
    "COMMENDATIONS_RECEIVED_VO", 
    "CYBER_SPORT_BLOCK", 
    "DOG_TAGS_PROGRESS_STATS_BLOCK", 
    "EPIC_COMMON_STATS_BLOCK", 
    "EPIC_PERSONAL_STATS_BLOCK", 
    "EPIC_TABS_BLOCK", 
    "EPIC_TEAMS_STATS_BLOCK", 
    "MAPS_TRAINING_RESULTS_BLOCK", 
    "MULTI_TEAM_TABS_BLOCK", 
    "PRESTIGE_PROGRESS_VO", 
    "PROGRESSIVE_REWARD_VO", 
    "QUESTS_PROGRESS_STATS_BLOCK", 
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
    "REGULAR_COMMON_STATS_BLOCK", 
    "REGULAR_PERSONAL_STATS_BLOCK", 
    "REGULAR_TABS_BLOCK", 
    "REGULAR_TEAMS_STATS_BLOCK", 
    "REGULAR_TEXT_STATS_BLOCK", 
    "STRONGHOLD_BATTLE_COMMON_STATS_BLOCK", 
    "STRONGHOLD_PERSONAL_STATS_BLOCK", 
    "STRONGHOLD_TEAMS_STATS_BLOCK", 
    "TOTAL_VO_META", 
    "VEHICLE_PROGRESS_STATS_BLOCK", 
    "backport", 
    "base", 
    "cybersport", 
    "epic", 
    "fortification", 
    "maps_training", 
    "ranked_battles", 
    "regular"
  ]
}

### gui.battle_results.templates.BATTLE_PASS_PROGRESS_STATS_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.templates.PRESTIGE_PROGRESS_VO

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.progress.PrestigeProgressVO"
}

### gui.battle_results.templates.RANKED_ENABLE_ANIMATION_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsEnableAnimation"
}

### gui.battle_results.templates.RANKED_RESULTS_STATE_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsStateBlock"
}

### gui.battle_results.templates.RANKED_RESULTS_STATUS_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsStatusBlock"
}

### gui.battle_results.templates.RANKED_SHOW_WIDGET_BLOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.templates — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.progress.BattlePassProgressBlock (Instance found in module global namespace)
- gui.battle_results.templates — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.progress.PrestigeProgressVO (Instance found in module global namespace)
- gui.battle_results.templates — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.ranked.RankedResultsEnableAnimation (Instance found in module global namespace)
- gui.battle_results.templates — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation (Instance found in module global namespace)
- gui.battle_results.templates — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.ranked.RankedResultsStateBlock (Instance found in module global namespace)
- gui.battle_results.templates — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.components.ranked.RankedResultsStatusBlock (Instance found in module global namespace)
- gui.battle_results.templates — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.templates — IMPORTS → gui.battle_results.templates.cybersport (Runtime module namespace reference)
- gui.battle_results.templates — IMPORTS → gui.battle_results.templates.epic (Runtime module namespace reference)
- gui.battle_results.templates — IMPORTS → gui.battle_results.templates.fortification (Runtime module namespace reference)
- gui.battle_results.templates — IMPORTS → gui.battle_results.templates.maps_training (Runtime module namespace reference)
- gui.battle_results.templates — IMPORTS → gui.battle_results.templates.ranked_battles (Runtime module namespace reference)
- gui.battle_results.templates — IMPORTS → gui.battle_results.templates.regular (Runtime module namespace reference)
- gui.battle_results.templates — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:27Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 14 relationships.
