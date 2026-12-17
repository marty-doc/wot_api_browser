# gui.battle_results.pbs_helpers.team_stats_helpers runtime API

- Module: gui.battle_results.pbs_helpers.team_stats_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:12Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.battle_results.pbs_helpers.team_stats_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "summarizeInfo", 
      "fields", 
      "_"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.pbs_helpers.team_stats_helpers.getPlayerContextMenuArgs

- Kind: function
- Signature: (reusable, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "reusable", 
      "databaseID", 
      "vehicleCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.pbs_helpers.team_stats_helpers.getStatsParamValue

- Kind: function
- Signature: (summarizeInfo, fields, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "summarizeInfo", 
      "fields", 
      "_"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.pbs_helpers.team_stats_helpers.hasArtilleryStrike

- Kind: function
- Signature: (summarizeInfo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summarizeInfo", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.pbs_helpers.team_stats_helpers.hasStunEfficiency

- Kind: function
- Signature: (summarizeInfo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summarizeInfo", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.pbs_helpers.team_stats_helpers.isNotPersonalBattleResult

- Kind: function
- Signature: (summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.pbs_helpers.team_stats_helpers.isPersonalBattleResult

- Kind: function
- Signature: (summarizeInfo, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summarizeInfo", 
      "battleResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 38, 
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

- gui.battle_results.pbs_helpers.team_stats_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:12Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 1 relationships.
