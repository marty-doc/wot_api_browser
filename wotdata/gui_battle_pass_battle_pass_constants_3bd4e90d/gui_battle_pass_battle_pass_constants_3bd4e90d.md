# gui.battle_pass.battle_pass_constants runtime API

- Module: gui.battle_pass.battle_pass_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:56Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.battle_pass.battle_pass_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BonusesLayoutConsts", 
    "ChapterState", 
    "Enum", 
    "MIN_LEVEL", 
    "absolute_import", 
    "unique"
  ]
}

### gui.battle_pass.battle_pass_constants.BonusesLayoutConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BIG_ICON_KEY", 
    "BOOL_VALUES", 
    "ID_KEY", 
    "INT_VALUES", 
    "LEVEL_KEY", 
    "MAIN_KEYS", 
    "OVERRIDE_KEY", 
    "PRIORITY_KEY", 
    "RARITY", 
    "VISIBILITY_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_constants.ChapterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_pass.battle_pass_constants.Enum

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

### gui.battle_pass.battle_pass_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_constants.Enum", 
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

### gui.battle_pass.battle_pass_constants.MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_pass.battle_pass_constants.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- gui.battle_pass.battle_pass_constants.BonusesLayoutConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_constants.ChapterState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_constants.Enum — DECLARES_METHOD → gui.battle_pass.battle_pass_constants.Enum._convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:56Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 4 relationships.
