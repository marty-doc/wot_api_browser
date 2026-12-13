# gui.ranked_battles.ranked_builders.leagues_vos runtime API

- Module: gui.ranked_battles.ranked_builders.leagues_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:08Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_builders.leagues_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "R", 
    "backport", 
    "getEfficiencyVO", 
    "getLeagueVO", 
    "getRatingVO", 
    "getStatVO", 
    "getStatsVO", 
    "ranked_formatters", 
    "shared_vos", 
    "text_styles", 
    "typing"
  ]
}

### gui.ranked_battles.ranked_builders.leagues_vos.getEfficiencyVO

- Kind: function
- Signature: (currentSeasonEfficiency, currentSeasonEfficiencyDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_builders.leagues_vos.getLeagueVO

- Kind: function
- Signature: (leagueID, isSprinter, isTop, yearLBsize, isYearLBEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_builders.leagues_vos.getRatingVO

- Kind: function
- Signature: (rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_builders.leagues_vos.getStatVO

- Kind: function
- Signature: (value, statKey, iconKey, tooltipKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_builders.leagues_vos.getStatsVO

- Kind: function
- Signature: (amountStepsInLeagues, amountBattlesInLeagues, amountSteps, amountBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → gui.ranked_battles.ranked_builders.shared_vos (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → gui.ranked_battles.ranked_formatters (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:08Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
