# advent_calendar_ho.messenger runtime API

- Module: advent_calendar_ho.messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:26Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### advent_calendar_ho.messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 4, 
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
  "owner_class": "advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter"
}

### advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter"
}

### advent_calendar_ho.messenger.registerAdventCalendarHOQuestRewardFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.messenger.registerQuestRewardFormatter

- Kind: function
- Signature: (formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:37:26Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
