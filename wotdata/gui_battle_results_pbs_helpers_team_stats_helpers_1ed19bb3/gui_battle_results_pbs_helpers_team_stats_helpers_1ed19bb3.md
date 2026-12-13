# gui.battle_results.pbs_helpers.team_stats_helpers runtime API

- Module: gui.battle_results.pbs_helpers.team_stats_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:35Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.battle_results.pbs_helpers.team_stats_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getMileageValue", 
    "getPlayerContextMenuArgs", 
    "getStatsParamValue", 
    "hasArtilleryStrike", 
    "hasStunEfficiency", 
    "isNotPersonalBattleResult", 
    "isPersonalBattleResult", 
    "typing"
  ]
}

### gui.battle_results.pbs_helpers.team_stats_helpers.getMileageValue

- Kind: function
- Signature: (summarizeInfo, fields, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.pbs_helpers.team_stats_helpers.getPlayerContextMenuArgs

- Kind: function
- Signature: (reusable, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.pbs_helpers.team_stats_helpers.getStatsParamValue

- Kind: function
- Signature: (summarizeInfo, fields, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.pbs_helpers.team_stats_helpers.hasArtilleryStrike

- Kind: function
- Signature: (summarizeInfo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.pbs_helpers.team_stats_helpers.hasStunEfficiency

- Kind: function
- Signature: (summarizeInfo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.pbs_helpers.team_stats_helpers.isNotPersonalBattleResult

- Kind: function
- Signature: (summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.pbs_helpers.team_stats_helpers.isPersonalBattleResult

- Kind: function
- Signature: (summarizeInfo, battleResult)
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

- gui.battle_results.pbs_helpers.team_stats_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:50Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 1 relationships.
