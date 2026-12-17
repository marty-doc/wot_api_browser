# comp7.gui.impl.gen.view_models.views.lobby.enums runtime API

- Module: comp7.gui.impl.gen.view_models.views.lobby.enums
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:54:52Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### comp7.gui.impl.gen.view_models.views.lobby.enums

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Division", 
    "Enum", 
    "IntEnum", 
    "MetaRootViews", 
    "Rank", 
    "SeasonName", 
    "SeasonPointState", 
    "StatisticsMode", 
    "TournamentName"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.enums.Division

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "D", 
    "E", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.enums.Enum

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

### comp7.gui.impl.gen.view_models.views.lobby.enums.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.enums.Enum", 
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

### comp7.gui.impl.gen.view_models.views.lobby.enums.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.enums.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.enums.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.enums.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.enums.SeasonPointState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACHIEVED", 
    "NOTACHIEVED", 
    "POSSIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.enums.StatisticsMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAY", 
    "SEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.enums.TournamentName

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.gen.view_models.views.lobby.enums.Division — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.Enum — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.enums.Enum._convert (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.enums.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.Rank — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.SeasonPointState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.StatisticsMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.enums.TournamentName — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:54:52Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
