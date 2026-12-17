# advent_calendar.skeletons runtime API

- Module: advent_calendar.skeletons
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:03Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### advent_calendar.skeletons

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AdventCalendarController", 
    "IAdventCalendarController", 
    "absolute_import", 
    "game_controller", 
    "registerAdventCalendarController", 
    "registerGameControllers"
  ]
}

### advent_calendar.skeletons.AdventCalendarController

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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__filterFunc

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__getProgressionRewardQuestsOrdered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__getTimeTillPhaseChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__getTimeToNextDoor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__isEnableChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onDoorSuccessfulOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onEventsCacheSynced

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onNotifyDoorChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__openAdventCalendarDoor

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__startNotifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.getDoorOpenQuestName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.getDoorOpenTokenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.AdventCalendarController", 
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

### advent_calendar.skeletons.AdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.AdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.AdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController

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

### advent_calendar.skeletons.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController", 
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

### advent_calendar.skeletons.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.IAdventCalendarController"
}

### advent_calendar.skeletons.registerAdventCalendarController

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
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.skeletons.registerGameControllers

- Kind: function
- Signature: (controllersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "controllersList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 227, 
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

- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__filterFunc (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__getProgressionRewardQuestsOrdered (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__getTimeTillPhaseChange (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__getTimeToNextDoor (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__isEnableChanged (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onConfigChanged (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onDoorSuccessfulOpened (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onEventsCacheSynced (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onNotifyDoorChanged (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onSettingsChanged (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__onTokensUpdate (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__openAdventCalendarDoor (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__startNotifiers (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController._AdventCalendarController__update (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.fini (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.onDisconnected (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.onLobbyInited (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.AdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.config (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.AdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.skeletons.AdventCalendarController — INHERITS → advent_calendar.skeletons.game_controller.IAdventCalendarController (Runtime class __bases__)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.skeletons.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.skeletons — IMPORTS → advent_calendar.skeletons.game_controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:03Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 72 relationships.
