# advent_calendar.messenger runtime API

- Module: advent_calendar.messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:21Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### advent_calendar.messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AdventCalendarQuestRewardFormatter", 
    "absolute_import", 
    "formatters", 
    "registerAdventCalendarTokenQuestsSubFormatters", 
    "registerTokenQuestsSubFormatters"
  ]
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_AdventCalendarQuestRewardFormatter__COMPLETED_LAST_PROGRESSION_QUEST_TEMPLATE", 
    "_AdventCalendarQuestRewardFormatter__COMPLETED_PROGRESSION_QUEST_TEMPLATE", 
    "_AdventCalendarQuestRewardFormatter__COMPLETED_QUESTS_TEMPLATE", 
    "_AdventCalendarQuestRewardFormatter__DAY_PATTERN", 
    "_AdventCalendarQuestRewardFormatter__adventCalendarCtrl", 
    "_AdventCalendarQuestRewardFormatter__getDayIdFromQuest", 
    "_AdventCalendarQuestRewardFormatter__getTemplateData", 
    "_AdventCalendarQuestRewardFormatter__handleProgressionQuests", 
    "_AdventCalendarQuestRewardFormatter__handleQuests", 
    "_format", 
    "_isAdventDayQuest", 
    "_isQuestOfThisGroup", 
    "format", 
    "getCollectedQuestFormatter"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getDayIdFromQuest

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData

- Kind: method
- Signature: (self, questID, detailRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests

- Kind: method
- Signature: (self, questID, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests

- Kind: method
- Signature: (self, questID, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isAdventDayQuest

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

### advent_calendar.messenger.registerAdventCalendarTokenQuestsSubFormatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.messenger.registerTokenQuestsSubFormatters

- Kind: function
- Signature: (formatters)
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

- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getDayIdFromQuest (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter._format (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isAdventDayQuest (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter.format (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- advent_calendar.messenger — IMPORTS → advent_calendar.messenger.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:21Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
