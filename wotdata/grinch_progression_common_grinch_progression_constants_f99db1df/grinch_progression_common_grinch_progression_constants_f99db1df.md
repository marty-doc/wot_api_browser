# grinch_progression_common.grinch_progression_constants runtime API

- Module: grinch_progression_common.grinch_progression_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:24Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### grinch_progression_common.grinch_progression_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_PROGRESS_CATEGORY", 
    "Configs", 
    "ConstInjector", 
    "Enum", 
    "ProgressionStates", 
    "REQUEST_COOLDOWN", 
    "absolute_import", 
    "constants"
  ]
}

### grinch_progression_common.grinch_progression_constants.BATTLE_PROGRESS_CATEGORY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "WR_RANDOM_QUESTS", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_progression_common.grinch_progression_constants.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_PROGRESSION_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression_common.grinch_progression_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression_common.grinch_progression_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression_common.grinch_progression_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression_common.grinch_progression_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression_common.grinch_progression_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression_common.grinch_progression_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression_common.grinch_progression_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression_common.grinch_progression_constants.Enum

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

### grinch_progression_common.grinch_progression_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression_common.grinch_progression_constants.Enum", 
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

### grinch_progression_common.grinch_progression_constants.ProgressionStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "OFF_CHAPTER", 
    "RESUME", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression_common.grinch_progression_constants.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CMD_GP_OPEN_STEP", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.REQUEST_COOLDOWN", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_progression_common.grinch_progression_constants.BATTLE_PROGRESS_CATEGORY — INHERITS → constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.BATTLE_PROGRESS_CATEGORY — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.ConstInjector — DECLARES_METHOD → grinch_progression_common.grinch_progression_constants.ConstInjector._isEligible (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.ConstInjector — DECLARES_METHOD → grinch_progression_common.grinch_progression_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.ConstInjector — DECLARES_METHOD → grinch_progression_common.grinch_progression_constants.ConstInjector.inject (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.Enum — DECLARES_METHOD → grinch_progression_common.grinch_progression_constants.Enum._convert (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.ProgressionStates — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.REQUEST_COOLDOWN — INHERITS → constants.REQUEST_COOLDOWN (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.REQUEST_COOLDOWN — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants — IMPORTS → constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:24Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 13 relationships.
