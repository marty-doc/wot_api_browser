# uilogging.clan_supply.constants runtime API

- Module: uilogging.clan_supply.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:54Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### uilogging.clan_supply.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ClanSupplyLogAction", 
    "ClanSupplyLogKeys", 
    "Enum", 
    "FEATURE", 
    "absolute_import"
  ]
}

### uilogging.clan_supply.constants.ClanSupplyLogAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE", 
    "OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.clan_supply.constants.ClanSupplyLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_BUTTON", 
    "CLAN_LANDING", 
    "HANGAR_HEADER", 
    "NOTIFICATION", 
    "PROGRESSION_SCREEN", 
    "QUESTS_SCREEN", 
    "SIDEBAR_PROGRESSION", 
    "SIDEBAR_QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.clan_supply.constants.Enum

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

### uilogging.clan_supply.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.clan_supply.constants.Enum", 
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

### uilogging.clan_supply.constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.clan_supply.constants.ClanSupplyLogAction — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.clan_supply.constants.ClanSupplyLogKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.clan_supply.constants.Enum — DECLARES_METHOD → uilogging.clan_supply.constants.Enum._convert (Runtime class dictionary)
- uilogging.clan_supply.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:54Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
