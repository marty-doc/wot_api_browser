# uilogging.dog_tags.logging_constants runtime API

- Module: uilogging.dog_tags.logging_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:58Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### uilogging.dog_tags.logging_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DogTagAchievementStates", 
    "DogTagActions", 
    "DogTagButtons", 
    "DogTagKeys", 
    "DogTagsViewKeys", 
    "Enum", 
    "FEATURE", 
    "MIN_VIEW_TIME", 
    "absolute_import"
  ]
}

### uilogging.dog_tags.logging_constants.DogTagAchievementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "IN_PROGRESS", 
    "NO_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.dog_tags.logging_constants.DogTagActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLICK", 
    "DISPLAY", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.dog_tags.logging_constants.DogTagButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "INFO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.dog_tags.logging_constants.DogTagKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACHIEVEMENT_CARD", 
    "ANIMATION_TOOLTIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.dog_tags.logging_constants.DogTagsViewKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "ANIMATED_DOG_TAG", 
    "DOG_TAG", 
    "HANGAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.dog_tags.logging_constants.Enum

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

### uilogging.dog_tags.logging_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.dog_tags.logging_constants.Enum", 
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

### uilogging.dog_tags.logging_constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.dog_tags.logging_constants.MIN_VIEW_TIME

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

- uilogging.dog_tags.logging_constants.DogTagAchievementStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logging_constants.DogTagActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logging_constants.DogTagButtons — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logging_constants.DogTagKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logging_constants.DogTagsViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.dog_tags.logging_constants.Enum — DECLARES_METHOD → uilogging.dog_tags.logging_constants.Enum._convert (Runtime class dictionary)
- uilogging.dog_tags.logging_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:58Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
