# helpers.ingame_tournament_helper runtime API

- Module: helpers.ingame_tournament_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:36Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### helpers.ingame_tournament_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Enum", 
    "IngameTournamentBracketType", 
    "IngameTournamentLogoSize", 
    "IngameTournamentMatchState", 
    "IngameTournamentState", 
    "IngameTournamentType", 
    "IngameTournamentUrlType", 
    "absolute_import"
  ]
}

### helpers.ingame_tournament_helper.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.ingame_tournament_helper.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.ingame_tournament_helper.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.ingame_tournament_helper.IngameTournamentBracketType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DE", 
    "RR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### helpers.ingame_tournament_helper.IngameTournamentLogoSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXTRA_LARGE", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### helpers.ingame_tournament_helper.IngameTournamentMatchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "IN_LIVE", 
    "UPCOMING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### helpers.ingame_tournament_helper.IngameTournamentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BETWEEN_SHOWMATCHES", 
    "FINISHED", 
    "INTRO", 
    "IN_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### helpers.ingame_tournament_helper.IngameTournamentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "OLS", 
    "WCI", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### helpers.ingame_tournament_helper.IngameTournamentUrlType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DOUYIN", 
    "HUYA", 
    "TWITCH", 
    "YOUTUBE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.ingame_tournament_helper.Enum — DECLARES_METHOD → helpers.ingame_tournament_helper.Enum._convert (Runtime class dictionary)
- helpers.ingame_tournament_helper.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.ingame_tournament_helper.IngameTournamentBracketType — INHERITS → enum.Enum (Runtime class __bases__)
- helpers.ingame_tournament_helper.IngameTournamentLogoSize — INHERITS → enum.Enum (Runtime class __bases__)
- helpers.ingame_tournament_helper.IngameTournamentMatchState — INHERITS → enum.Enum (Runtime class __bases__)
- helpers.ingame_tournament_helper.IngameTournamentState — INHERITS → enum.Enum (Runtime class __bases__)
- helpers.ingame_tournament_helper.IngameTournamentType — INHERITS → enum.Enum (Runtime class __bases__)
- helpers.ingame_tournament_helper.IngameTournamentUrlType — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:36Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
