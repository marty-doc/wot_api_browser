# advent_calendar.messenger runtime API

- Module: advent_calendar.messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:00Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### advent_calendar.messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 14, 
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
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData

- Kind: method
- Signature: (self, questID, detailRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "detailRewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests

- Kind: method
- Signature: (self, questID, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests

- Kind: method
- Signature: (self, questID, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isAdventDayQuest

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.registerAdventCalendarTokenQuestsSubFormatters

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
    "filename": "advent_calendar/scripts/client/advent_calendar/messenger/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.registerTokenQuestsSubFormatters

- Kind: function
- Signature: (formatters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "formatters"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 473, 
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

- 2026-12-17T11:47:00Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
