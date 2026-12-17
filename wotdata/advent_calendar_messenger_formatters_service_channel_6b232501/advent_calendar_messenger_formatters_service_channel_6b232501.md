# advent_calendar.messenger.formatters.service_channel runtime API

- Module: advent_calendar.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:01Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### advent_calendar.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AdventCalendarProgressionAchievesFormatter", 
    "LOOTBOX_TOKEN_PREFIX", 
    "LootBoxAchievesFormatter", 
    "absolute_import", 
    "g_settings"
  ]
}

### advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.LootBoxAchievesFormatter"
  ]
}

### advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/service_channel.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.service_channel.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extractAchievements", 
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 5183, 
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

- advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter._processTokens (Runtime class dictionary)
- advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter — INHERITS → messenger.formatters.service_channel.LootBoxAchievesFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter._extractAchievements (Runtime class dictionary)
- advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter._processTokens (Runtime class dictionary)
- advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:01Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.
