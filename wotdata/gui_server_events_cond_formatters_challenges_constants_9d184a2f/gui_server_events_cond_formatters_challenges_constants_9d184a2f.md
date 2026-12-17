# gui.server_events.cond_formatters.challenges.constants runtime API

- Module: gui.server_events.cond_formatters.challenges.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:58Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.server_events.cond_formatters.challenges.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACHIEVEMENT_TEXT_RES", 
    "CHALLENGES_BATTLE_RESULT_ICONS", 
    "CONDITION_TEXT_RES", 
    "ConditionIcon", 
    "DEFAULT_CONDITION_TEXT_RES", 
    "DEFAULT_CONDITION_TITLE_TEXT_RES", 
    "Enum", 
    "R", 
    "TemplateParam", 
    "TextResKey", 
    "absolute_import"
  ]
}

### gui.server_events.cond_formatters.challenges.constants.ConditionIcon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMPLEX", 
    "DAMAGE_BLOCK", 
    "DEFAULT", 
    "DISCOVER", 
    "HIT", 
    "HURT_VEHICLES", 
    "KILL_VEHICLES", 
    "MODULE_CRIT", 
    "RAM", 
    "TOP", 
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

### gui.server_events.cond_formatters.challenges.constants.Enum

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

### gui.server_events.cond_formatters.challenges.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.constants.Enum", 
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

### gui.server_events.cond_formatters.challenges.constants.TemplateParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLASS_COUNT", 
    "DISTANCE", 
    "GOAL", 
    "TIME_LIMIT", 
    "VEHICLE_CLASS", 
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

### gui.server_events.cond_formatters.challenges.constants.TextResKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CLASSES", 
    "CLASSES_DIVERSITY", 
    "COMPARE_WITH_MAX_HEALTH", 
    "EVENT_COUNT", 
    "LIMITED_TIME", 
    "MAX_DISTANCE", 
    "MIN_DISTANCE", 
    "RAMMING", 
    "TITLE", 
    "TOTAL", 
    "WHILE_ENEMY_INVISIBLE", 
    "WHILE_FULL_HEALTH", 
    "WHILE_INVISIBLE", 
    "WITHIN_VIEW_RANGE", 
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

- gui.server_events.cond_formatters.challenges.constants.ConditionIcon — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.constants.ConditionIcon — INHERITS → enum.Enum (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.constants.Enum — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.constants.Enum._convert (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.constants.TemplateParam — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.constants.TemplateParam — INHERITS → enum.Enum (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.constants.TextResKey — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.constants.TextResKey — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:58Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 8 relationships.
