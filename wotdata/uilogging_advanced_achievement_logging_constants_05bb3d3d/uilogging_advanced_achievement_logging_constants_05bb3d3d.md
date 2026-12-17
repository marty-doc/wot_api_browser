# uilogging.advanced_achievement.logging_constants runtime API

- Module: uilogging.advanced_achievement.logging_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:53Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### uilogging.advanced_achievement.logging_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AdvancedAchievementActions", 
    "AdvancedAchievementButtons", 
    "AdvancedAchievementInfoKeys", 
    "AdvancedAchievementKeys", 
    "AdvancedAchievementStates", 
    "AdvancedAchievementSubcategory", 
    "AdvancedAchievementViewKey", 
    "Enum", 
    "FEATURE", 
    "absolute_import"
  ]
}

### uilogging.advanced_achievement.logging_constants.AdvancedAchievementActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLICK", 
    "DISPLAY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logging_constants.AdvancedAchievementButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CATALOG", 
    "DOG_TAG_PREVIEW", 
    "GOBLET", 
    "MORE_REWARDS", 
    "TO_ACHIEVEMENT", 
    "TO_RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logging_constants.AdvancedAchievementInfoKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ANOTHER_PLAYER", 
    "MULTIPLE", 
    "PLAYER", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logging_constants.AdvancedAchievementKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACHIEVEMENT_CARD", 
    "ANOTHER_PLAYER", 
    "EARNING_NOTIFICATION", 
    "SUBCATEGORY", 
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

### uilogging.advanced_achievement.logging_constants.AdvancedAchievementStates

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

### uilogging.advanced_achievement.logging_constants.AdvancedAchievementSubcategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "NATIONS", 
    "TROPHY", 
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

### uilogging.advanced_achievement.logging_constants.AdvancedAchievementViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CATALOG", 
    "EARNING", 
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "PLAYER_COLLECTION", 
    "REWARD_SCREEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logging_constants.Enum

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

### uilogging.advanced_achievement.logging_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logging_constants.Enum", 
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

### uilogging.advanced_achievement.logging_constants.FEATURE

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

- uilogging.advanced_achievement.logging_constants.AdvancedAchievementActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logging_constants.AdvancedAchievementButtons — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logging_constants.AdvancedAchievementInfoKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logging_constants.AdvancedAchievementKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logging_constants.AdvancedAchievementStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logging_constants.AdvancedAchievementSubcategory — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logging_constants.AdvancedAchievementViewKey — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logging_constants.Enum — DECLARES_METHOD → uilogging.advanced_achievement.logging_constants.Enum._convert (Runtime class dictionary)
- uilogging.advanced_achievement.logging_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:53Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 9 relationships.
