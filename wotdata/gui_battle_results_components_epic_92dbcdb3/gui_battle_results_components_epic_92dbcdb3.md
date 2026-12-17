# gui.battle_results.components.epic runtime API

- Module: gui.battle_results.components.epic
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:04Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.battle_results.components.epic

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleModificationItem", 
    "FLBattleTypeDescription", 
    "R", 
    "StrBattleModificationItem", 
    "backport", 
    "base"
  ]
}

### gui.battle_results.components.epic.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_results.components.epic.BattleModificationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_convert", 
    "arenaBonusTypes"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.epic.BattleModificationItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.BattleModificationItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/epic.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.epic.FLBattleTypeDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FLBattleTypeDescription__getDescription", 
    "_FLBattleTypeDescription__getRI", 
    "_FLBattleTypeDescription__getRS", 
    "getBattleTypeIconPath", 
    "getDescription", 
    "getShortDescription", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getDescription

- Kind: method
- Signature: (descriptionType, reservesModifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descriptionType", 
      "reservesModifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getRI

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getRS

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.epic.FLBattleTypeDescription.getBattleTypeIconPath

- Kind: method
- Signature: (reservesModifier=, sizeFolder=c_136x136)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reservesModifier", 
      "sizeFolder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "c_136x136"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.epic.FLBattleTypeDescription.getDescription

- Kind: method
- Signature: (reservesModifier=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reservesModifier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.epic.FLBattleTypeDescription.getShortDescription

- Kind: method
- Signature: (reservesModifier=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reservesModifier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.epic.FLBattleTypeDescription.getTitle

- Kind: method
- Signature: (reservesModifier=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reservesModifier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.epic.StrBattleModificationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.epic.BattleModificationItem"
  ]
}

### gui.battle_results.components.epic.StrBattleModificationItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.epic.StrBattleModificationItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/epic.py", 
    "first_line": 20, 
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

- gui.battle_results.components.epic.BattleModificationItem — DECLARES_METHOD → gui.battle_results.components.epic.BattleModificationItem._convert (Runtime class dictionary)
- gui.battle_results.components.epic.BattleModificationItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.epic.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getDescription (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getRI (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getRS (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_results.components.epic.FLBattleTypeDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_results.components.epic.FLBattleTypeDescription.getDescription (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_results.components.epic.FLBattleTypeDescription.getShortDescription (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_results.components.epic.FLBattleTypeDescription.getTitle (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.epic.StrBattleModificationItem — DECLARES_METHOD → gui.battle_results.components.epic.StrBattleModificationItem._convert (Runtime class dictionary)
- gui.battle_results.components.epic.StrBattleModificationItem — INHERITS → gui.battle_results.components.epic.BattleModificationItem (Runtime class __bases__)
- gui.battle_results.components.epic — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.epic — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:04Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
