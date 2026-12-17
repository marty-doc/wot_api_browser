# advanced_achievements_client.constants runtime API

- Module: advanced_achievements_client.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:40Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### advanced_achievements_client.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AchievementType", 
    "BONUS_PRIORITY_MAP", 
    "Enum", 
    "NEAREST_REQUIRED_COUNT", 
    "TROPHIES_ACHIEVEMENT_ID", 
    "absolute_import"
  ]
}

### advanced_achievements_client.constants.AchievementType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CUMULATIVE", 
    "REGULAR", 
    "STEPPED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advanced_achievements_client.constants.Enum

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

### advanced_achievements_client.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.constants.Enum", 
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

### advanced_achievements_client.constants.NEAREST_REQUIRED_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advanced_achievements_client.constants.TROPHIES_ACHIEVEMENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advanced_achievements_client.constants.AchievementType — INHERITS → enum.Enum (Runtime class __bases__)
- advanced_achievements_client.constants.Enum — DECLARES_METHOD → advanced_achievements_client.constants.Enum._convert (Runtime class dictionary)
- advanced_achievements_client.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:40Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.
