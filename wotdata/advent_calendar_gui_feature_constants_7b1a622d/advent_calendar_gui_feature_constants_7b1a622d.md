# advent_calendar.gui.feature.constants runtime API

- Module: advent_calendar.gui.feature.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:42Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### advent_calendar.gui.feature.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ADVENT_CALENDAR_DAY_TOKEN_PREFIX", 
    "ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "ADVENT_CALENDAR_OPEN_DOOR_TOKEN_PREFIX", 
    "ADVENT_CALENDAR_PREFIX", 
    "ADVENT_CALENDAR_PROGRESSION_QUEST", 
    "ADVENT_CALENDAR_PROGRESSION_QUEST_PREFIX", 
    "ADVENT_CALENDAR_QUEST_POSTFIX", 
    "ADVENT_CALENDAR_QUEST_PREFIX", 
    "ADVENT_CALENDAR_QUEST_RE_PATTERN", 
    "ADVENT_CALENDAR_TOKEN", 
    "ADVENT_PRESETS_WITH_DISABLED_ANIMATION", 
    "Enum", 
    "GUARANTEED_REWARD_GROUP_NAME", 
    "GraphicsPresetSystemSettings", 
    "MIN_AVAILABLE_DOORS_REQUIRED_FOR_NOTIFICATION", 
    "PROGRESSION_REWARD_TYPE_TO_ICON", 
    "RewardType", 
    "absolute_import"
  ]
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_DAY_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_OPEN_DOOR_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_PROGRESSION_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_PROGRESSION_QUEST_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_QUEST_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_QUEST_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_QUEST_RE_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.Enum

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

### advent_calendar.gui.feature.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.constants.Enum", 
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

### advent_calendar.gui.feature.constants.GUARANTEED_REWARD_GROUP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.feature.constants.GraphicsPresetSystemSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MAX", 
    "MEDIUM", 
    "ULTRA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.feature.constants.MIN_AVAILABLE_DOORS_REQUIRED_FOR_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.feature.constants.RewardType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BIG_LOOTBOX", 
    "CREW_MEMBER", 
    "STYLE_2D", 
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

- advent_calendar.gui.feature.constants.Enum — DECLARES_METHOD → advent_calendar.gui.feature.constants.Enum._convert (Runtime class dictionary)
- advent_calendar.gui.feature.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.feature.constants.GraphicsPresetSystemSettings — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.feature.constants.RewardType — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:42Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 4 relationships.
