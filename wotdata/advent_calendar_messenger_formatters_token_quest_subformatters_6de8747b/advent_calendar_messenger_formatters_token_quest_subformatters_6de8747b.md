# advent_calendar.messenger.formatters.token_quest_subformatters runtime API

- Module: advent_calendar.messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:01Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### advent_calendar.messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ADVENT_CALENDAR_PROGRESSION_QUEST", 
    "ADVENT_CALENDAR_QUEST_POSTFIX", 
    "ADVENT_CALENDAR_QUEST_PREFIX", 
    "AdventCalendarProgressionAchievesFormatter", 
    "AdventCalendarQuestRewardFormatter", 
    "AsyncTokenQuestsSubFormatter", 
    "IAdventCalendarController", 
    "MessageData", 
    "R", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "collectQuestRewardFormatter", 
    "dependency", 
    "g_settings", 
    "logging", 
    "re"
  ]
}

### advent_calendar.messenger.formatters.token_quest_subformatters.ADVENT_CALENDAR_PROGRESSION_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.ADVENT_CALENDAR_QUEST_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.ADVENT_CALENDAR_QUEST_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter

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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter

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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getDayIdFromQuest

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData

- Kind: method
- Signature: (self, questID, detailRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests

- Kind: method
- Signature: (self, questID, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests

- Kind: method
- Signature: (self, questID, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._isAdventDayQuest

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter", 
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

### advent_calendar.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dayID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "openedDoorsAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData"
}

### advent_calendar.messenger.formatters.token_quest_subformatters._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### advent_calendar.messenger.formatters.token_quest_subformatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.messenger.formatters.token_quest_subformatters.collectQuestRewardFormatter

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
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/advent_system_factory.py", 
    "first_line": 68, 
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

- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter._processTokens (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter — INHERITS → messenger.formatters.service_channel.LootBoxAchievesFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getDayIdFromQuest (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._format (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._isAdventDayQuest (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter.format (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → advent_calendar.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.messenger.formatters.token_quest_subformatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- advent_calendar.messenger.formatters.token_quest_subformatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar.messenger.formatters.token_quest_subformatters — IMPORTS → logging (Runtime module namespace reference)
- advent_calendar.messenger.formatters.token_quest_subformatters — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:01Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 52 relationships.
