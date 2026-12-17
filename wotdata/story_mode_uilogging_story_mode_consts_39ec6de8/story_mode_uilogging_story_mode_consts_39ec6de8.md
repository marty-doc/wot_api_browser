# story_mode.uilogging.story_mode.consts runtime API

- Module: story_mode.uilogging.story_mode.consts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:25Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### story_mode.uilogging.story_mode.consts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Enum", 
    "Features", 
    "LogActions", 
    "LogBattleResultStats", 
    "LogButtons", 
    "LogWindows", 
    "TOOLTIP_MIN_VIEW_TIME", 
    "absolute_import"
  ]
}

### story_mode.uilogging.story_mode.consts.Enum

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

### story_mode.uilogging.story_mode.consts.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.consts.Enum", 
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

### story_mode.uilogging.story_mode.consts.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ONBOARDING", 
    "STORY_MODE", 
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

### story_mode.uilogging.story_mode.consts.LogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AUTO_SELECT", 
    "CLICK", 
    "CLOSE", 
    "GAME_LOADING_CLOSE", 
    "OPEN", 
    "PLAY", 
    "SHOW", 
    "WATCHED", 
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

### story_mode.uilogging.story_mode.consts.LogBattleResultStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOST", 
    "WIN", 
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

### story_mode.uilogging.story_mode.consts.LogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ABOUT", 
    "APPLY", 
    "BATTLE", 
    "CLOSE", 
    "CONTINUE", 
    "GARAGE", 
    "HELP", 
    "INFO", 
    "OK", 
    "QUIT", 
    "RESTART_BATTLE", 
    "SELECT", 
    "SETTINGS", 
    "SKIP", 
    "SUBMIT", 
    "TAB", 
    "TAB_SECTION", 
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

### story_mode.uilogging.story_mode.consts.LogWindows

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "COMPLETED_TASKS_WARNING", 
    "CONGRATULATIONS", 
    "ENTRY_POINT", 
    "ENTRY_POINT_EVENT", 
    "ENTRY_POINT_TOOLTIP", 
    "ENTRY_POINT_TOOLTIP_EVENT", 
    "EPILOGUE", 
    "ESCAPE_MENU", 
    "EVENT_WELCOME", 
    "HELP", 
    "INFO_PAGE", 
    "INTRO_VIDEO", 
    "MISSION_SELECTION", 
    "MODE_SELECTOR_CARD", 
    "NEWBIE_ADVERTISING", 
    "OUTRO_VIDEO", 
    "POST_BATTLE", 
    "PRE_BATTLE", 
    "QUEUE", 
    "SETTINGS_MENU", 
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

### story_mode.uilogging.story_mode.consts.TOOLTIP_MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.uilogging.story_mode.consts.Enum — DECLARES_METHOD → story_mode.uilogging.story_mode.consts.Enum._convert (Runtime class dictionary)
- story_mode.uilogging.story_mode.consts.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.Features — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.Features — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.LogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.LogActions — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.LogBattleResultStats — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.LogBattleResultStats — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.LogButtons — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.LogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.LogWindows — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.consts.LogWindows — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:25Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 12 relationships.
