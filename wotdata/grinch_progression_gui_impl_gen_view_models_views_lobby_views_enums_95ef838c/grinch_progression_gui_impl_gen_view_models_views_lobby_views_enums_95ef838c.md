# grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums runtime API

- Module: grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:08Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Enum", 
    "HintState", 
    "MissionTypeEnum", 
    "RewardRarity", 
    "RewardState", 
    "VehicleRole"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.Enum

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

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.Enum", 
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

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.HintState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE", 
    "COINS", 
    "FINISH", 
    "MISSIONS", 
    "MOVE", 
    "NONE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.MissionTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ASSAULT", 
    "CARRIER", 
    "DEFENDER", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.RewardRarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMMON", 
    "EPIC", 
    "RARE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.RewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AVAILABLE", 
    "CLAIMED", 
    "NOTAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.VehicleRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT", 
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

- grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.Enum — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.Enum._convert (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.HintState — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.MissionTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.RewardRarity — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.RewardState — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums.VehicleRole — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:08Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
