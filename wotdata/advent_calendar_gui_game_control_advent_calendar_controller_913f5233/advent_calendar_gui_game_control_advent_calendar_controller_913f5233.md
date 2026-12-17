# advent_calendar.gui.game_control.advent_calendar_controller runtime API

- Module: advent_calendar.gui.game_control.advent_calendar_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:43Z
- Symbols: 256
- Resources: 0

## Runtime symbols

### advent_calendar.gui.game_control.advent_calendar_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_CALENDAR_PROGRESSION_QUEST_PREFIX", 
    "ADVENT_CALENDAR_QUEST_POSTFIX", 
    "ADVENT_CALENDAR_QUEST_PREFIX", 
    "ADVENT_CALENDAR_QUEST_RE_PATTERN", 
    "ADVENT_CALENDAR_TOKEN", 
    "AdventCalendarConfig", 
    "AdventCalendarController", 
    "AdventCalendarQuestsBonusGrouper", 
    "AsyncReturn", 
    "BrokenPromiseError", 
    "Configs", 
    "Event", 
    "GAME_PARAMS_KEY", 
    "IAdventCalendarController", 
    "IEventsCache", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "LootBoxTokensBonus", 
    "LootBoxesTooltipConfig", 
    "NotificationPriorityLevel", 
    "OPEN_DOOR_COMPLETED_TIMEOUT", 
    "QuestRewardsGroups", 
    "R", 
    "SECONDS_IN_DAY", 
    "SM_TYPE", 
    "SimpleNotifier", 
    "SystemMessages", 
    "TimeoutError", 
    "_TRACKING_CONFIGS", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "await_callback", 
    "backport", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "getProgressionRewardType", 
    "getQuestNeededTokensCount", 
    "logging", 
    "nextTick", 
    "re", 
    "time_utils", 
    "wg_async"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_PROGRESSION_QUEST_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_QUEST_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_QUEST_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_QUEST_RE_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "asDict", 
    "doorsCount", 
    "isSpecialDay", 
    "replace"
  ], 
  "bases": [
    "advent_calendar.helpers.server_settings.AdventCalendarConfig"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/helpers/server_settings.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.doorsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.isSpecialDay

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/helpers/server_settings.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/helpers/server_settings.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_AdventCalendarController__eventsCache", 
    "_AdventCalendarController__filterFunc", 
    "_AdventCalendarController__getProgressionRewardQuestsOrdered", 
    "_AdventCalendarController__getTimeTillPhaseChange", 
    "_AdventCalendarController__getTimeToNextDoor", 
    "_AdventCalendarController__hangarSpace", 
    "_AdventCalendarController__isEnableChanged", 
    "_AdventCalendarController__itemsCache", 
    "_AdventCalendarController__lobbyContext", 
    "_AdventCalendarController__onConfigChanged", 
    "_AdventCalendarController__onDoorSuccessfulOpened", 
    "_AdventCalendarController__onEventsCacheSynced", 
    "_AdventCalendarController__onNotifyDoorChanged", 
    "_AdventCalendarController__onSettingsChanged", 
    "_AdventCalendarController__onTokensUpdate", 
    "_AdventCalendarController__openAdventCalendarDoor", 
    "_AdventCalendarController__startNotifiers", 
    "_AdventCalendarController__update", 
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "fini", 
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
    "onDisconnected", 
    "onLobbyInited", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "advent_calendar.skeletons.game_controller.IAdventCalendarController"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__filterFunc

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getProgressionRewardQuestsOrdered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getTimeTillPhaseChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getTimeToNextDoor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__isEnableChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onDoorSuccessfulOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onEventsCacheSynced

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onNotifyDoorChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__openAdventCalendarDoor

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__startNotifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenQuestName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenTokenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController", 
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
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AdventCalendarQuestsBonusGrouper__goodiesCache", 
    "_emptyExtractor", 
    "_extractCrewBook", 
    "_extractCrewSkins", 
    "_extractCurrency", 
    "_extractCustomizations", 
    "_extractGoodies", 
    "_extractItems", 
    "_extractTokens", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._emptyExtractor

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCrewBook

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCrewSkins

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCurrency

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCustomizations

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractGoodies

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractItems

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractTokens

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper.group

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController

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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController", 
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

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.lootBoxID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.LootBoxesTooltipConfig"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.OPEN_DOOR_COMPLETED_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.game_control.advent_calendar_controller.QuestRewardsGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BOOSTERS", 
    "CREW_BONUSES_OR_X5", 
    "CURRENCIES_AND_PREMIUM", 
    "CUSTOMIZATIONS", 
    "EXPERIMENTAL_EQUIPMENT_AND_COMPONENTS", 
    "PROGRESSION_REWARDS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.SECONDS_IN_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.TimeoutError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### advent_calendar.gui.game_control.advent_calendar_controller._logger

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

### advent_calendar.gui.game_control.advent_calendar_controller.adisp_process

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

### advent_calendar.gui.game_control.advent_calendar_controller.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### advent_calendar.gui.game_control.advent_calendar_controller.getProgressionRewardType

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.getQuestNeededTokensCount

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.game_control.advent_calendar_controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.asDict (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.isSpecialDay (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.replace (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.doorsCount (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig — INHERITS → advent_calendar.helpers.server_settings.AdventCalendarConfig (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__filterFunc (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getProgressionRewardQuestsOrdered (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getTimeTillPhaseChange (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getTimeToNextDoor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__isEnableChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onConfigChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onDoorSuccessfulOpened (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onEventsCacheSynced (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onNotifyDoorChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onSettingsChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onTokensUpdate (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__openAdventCalendarDoor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__startNotifiers (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__update (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.fini (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.onDisconnected (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.onLobbyInited (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController — INHERITS → advent_calendar.skeletons.game_controller.IAdventCalendarController (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._emptyExtractor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCrewBook (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCrewSkins (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCurrency (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCustomizations (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractGoodies (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractItems (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractTokens (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper.group (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.clear (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.fini (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActions (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getCompensation (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getEvents (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getGroups (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getItemAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getRentAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.init (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.start (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.stop (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.update (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isStarted (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.prefetcher (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.questsProgress (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.destroy (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.init (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.inited (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isPremium (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.space (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceID (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spacePath (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.fini (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.init (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.update (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.items (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.clear (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.update (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.format (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getBox (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — DECLARES_PROPERTY → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig.asDict (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig.replace (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig — INHERITS → helpers.server_settings.LootBoxesTooltipConfig (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.QuestRewardsGroups — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier — DECLARES_METHOD → advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.TimeoutError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.game_control.advent_calendar_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- advent_calendar.gui.game_control.advent_calendar_controller — IMPORTS → Event (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller — IMPORTS → logging (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:43Z | runtime_introspection | Read-only REPL inventory: 256 symbols and 247 relationships.
