# gui.selectable_reward.constants runtime API

- Module: gui.selectable_reward.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:44Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.selectable_reward.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_PASS_OFFER_TOKEN_PREFIX", 
    "EPIC_OFFER_TOKEN_PREFIX", 
    "Enum", 
    "FEATURE_TO_PREFIX", 
    "Features", 
    "SELECTABLE_BONUS_NAME", 
    "YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX"
  ]
}

### gui.selectable_reward.constants.BATTLE_PASS_OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.selectable_reward.constants.EPIC_OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.selectable_reward.constants.Enum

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

### gui.selectable_reward.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.constants.Enum", 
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

### gui.selectable_reward.constants.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EPIC", 
    "RANKED", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.selectable_reward.constants.SELECTABLE_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.selectable_reward.constants.YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX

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

- gui.selectable_reward.constants.Enum — DECLARES_METHOD → gui.selectable_reward.constants.Enum._convert (Runtime class dictionary)
- gui.selectable_reward.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.constants.Features — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:44Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 3 relationships.
