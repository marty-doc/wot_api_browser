# advent_calendar_ho.messenger runtime API

- Module: advent_calendar_ho.messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:15Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### advent_calendar_ho.messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AdventCalendarHOProgressionAchievesFormatter", 
    "absolute_import", 
    "formatters", 
    "registerAdventCalendarHOQuestRewardFormatter", 
    "registerQuestRewardFormatter"
  ]
}

### advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_processHOTokens", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter"
  ]
}

### advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter._processHOTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/messenger/formatters/service_channel.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/messenger/formatters/service_channel.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.messenger.registerAdventCalendarHOQuestRewardFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/messenger/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.messenger.registerQuestRewardFormatter

- Kind: function
- Signature: (formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "formatter"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/advent_system_factory.py", 
    "first_line": 60, 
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

- advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter — DECLARES_METHOD → advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter._processHOTokens (Runtime class dictionary)
- advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter — DECLARES_METHOD → advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter — INHERITS → advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter (Runtime class __bases__)
- advent_calendar_ho.messenger — IMPORTS → advent_calendar_ho.messenger.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:15Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
