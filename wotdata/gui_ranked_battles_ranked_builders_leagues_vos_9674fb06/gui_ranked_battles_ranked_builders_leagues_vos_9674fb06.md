# gui.ranked_battles.ranked_builders.leagues_vos runtime API

- Module: gui.ranked_battles.ranked_builders.leagues_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:17Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_builders.leagues_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "currentSeasonEfficiency", 
      "currentSeasonEfficiencyDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/leagues_vos.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.leagues_vos.getLeagueVO

- Kind: function
- Signature: (leagueID, isSprinter, isTop, yearLBsize, isYearLBEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "leagueID", 
      "isSprinter", 
      "isTop", 
      "yearLBsize", 
      "isYearLBEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/leagues_vos.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.leagues_vos.getRatingVO

- Kind: function
- Signature: (rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rating"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/leagues_vos.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.leagues_vos.getStatVO

- Kind: function
- Signature: (value, statKey, iconKey, tooltipKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "statKey", 
      "iconKey", 
      "tooltipKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/shared_vos.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.leagues_vos.getStatsVO

- Kind: function
- Signature: (amountStepsInLeagues, amountBattlesInLeagues, amountSteps, amountBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "amountStepsInLeagues", 
      "amountBattlesInLeagues", 
      "amountSteps", 
      "amountBattles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/leagues_vos.py", 
    "first_line": 83, 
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

- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → gui.ranked_battles.ranked_builders.shared_vos (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → gui.ranked_battles.ranked_formatters (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:17Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
