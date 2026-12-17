# uilogging.seniority_awards.constants runtime API

- Module: uilogging.seniority_awards.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:03Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### uilogging.seniority_awards.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Enum", 
    "SeniorityAwardsFeatures", 
    "SeniorityAwardsLogActions", 
    "SeniorityAwardsLogButtons", 
    "SeniorityAwardsLogKeys", 
    "SeniorityAwardsLogSpaces", 
    "absolute_import"
  ]
}

### uilogging.seniority_awards.constants.Enum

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

### uilogging.seniority_awards.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.constants.Enum", 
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

### uilogging.seniority_awards.constants.SeniorityAwardsFeatures

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FEATURE", 
    "VEHICLE_SELECTION_FEATURE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.seniority_awards.constants.SeniorityAwardsLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLICK", 
    "DISPLAYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.seniority_awards.constants.SeniorityAwardsLogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLAIM_BUTTON", 
    "SELECT_BUTTON", 
    "SHOP_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.seniority_awards.constants.SeniorityAwardsLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COINS_NOTIFICATION", 
    "MULTIPLE_TOKENS_NOTIFICATION_ERROR", 
    "REWARD_NOTIFICATION", 
    "TIMEOUT_NOTIFICATION_ERROR", 
    "VEHICLE_SELECTION_NOTIFICATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.seniority_awards.constants.SeniorityAwardsLogSpaces

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.seniority_awards.constants.Enum — DECLARES_METHOD → uilogging.seniority_awards.constants.Enum._convert (Runtime class dictionary)
- uilogging.seniority_awards.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsFeatures — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsFeatures — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsLogButtons — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsLogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsLogKeys — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsLogKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsLogSpaces — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.constants.SeniorityAwardsLogSpaces — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:03Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 12 relationships.
