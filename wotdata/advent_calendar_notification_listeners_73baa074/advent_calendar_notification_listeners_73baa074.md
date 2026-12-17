# advent_calendar.notification.listeners runtime API

- Module: advent_calendar.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:02Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### advent_calendar.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "AdventCalendar", 
    "AvailableDoorsNotificationState", 
    "BaseReminderListener", 
    "BigWorld", 
    "DoorState", 
    "DoorsAvailableDecorator", 
    "DoorsAvailableListener", 
    "IAdventCalendarController", 
    "IItemsCache", 
    "MIN_AVAILABLE_DOORS_REQUIRED_FOR_NOTIFICATION", 
    "NOTIFICATION_TYPE", 
    "NotificationData", 
    "NotificationPriorityLevel", 
    "SimpleNotifier", 
    "absolute_import", 
    "dependency", 
    "getAdventCalendarSetting", 
    "getDoorState", 
    "setAdventCalendarSetting", 
    "time_utils", 
    "uuid"
  ]
}

### advent_calendar.notification.listeners.ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.notification.listeners.AdventCalendar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FIRST_ENTRY_NOTIFICATION_SHOWING_DAY", 
    "INTRO_SHOWN", 
    "LAST_DAY_POPUP_SEEN", 
    "LAST_HIGHLIGHTED_DOOR", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.notification.listeners.AvailableDoorsNotificationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DOORS_AVAILABLE", 
    "FIRST_ENTRY", 
    "POST_EVENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.notification.listeners.BaseReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_cmpNotifications", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getNotificationId", 
    "_getNotificationType", 
    "_notify", 
    "_notifyOrRemove", 
    "_removeNotification"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### advent_calendar.notification.listeners.BaseReminderListener._cmpNotifications

- Kind: method
- Signature: (self, new, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "new", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.BaseReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.BaseReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.notification.listeners.BaseReminderListener._getNotificationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.BaseReminderListener._getNotificationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.BaseReminderListener._notify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.notification.listeners.BaseReminderListener._notifyOrRemove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isAdding", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.notification.listeners.BaseReminderListener._removeNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLOSED", 
    "EXPIRED", 
    "OPENED", 
    "READY_TO_OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.notification.listeners.DoorsAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DoorsAvailableDecorator__makeEntity", 
    "_DoorsAvailableDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### advent_calendar.notification.listeners.DoorsAvailableDecorator._DoorsAvailableDecorator__makeEntity

- Kind: method
- Signature: (self, linkageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "linkageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/decorators.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableDecorator._DoorsAvailableDecorator__makeSettings

- Kind: method
- Signature: (priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/decorators.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/decorators.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/decorators.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "MSG_ID", 
    "_POPUP_NOTIFICATION_DELAY", 
    "_adventController", 
    "_cancelPopUpNotificationCallback", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getDelay", 
    "_getFinalDayDelta", 
    "_getNotificationInfo", 
    "_getNotificationName", 
    "_isFirstDayPostEvent", 
    "_isLastDayPostEvent", 
    "_itemsCache", 
    "_notifyOrRemoveOrDelay", 
    "_startFinalDayNotifier", 
    "_stopFinalDayNotifier", 
    "_tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### advent_calendar.notification.listeners.DoorsAvailableListener._cancelPopUpNotificationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._createNotificationData

- Kind: method
- Signature: (self, savedData, priorityLevel, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "savedData", 
      "priorityLevel"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._getFinalDayDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._getNotificationInfo

- Kind: method
- Signature: (self, availableDoorsAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "availableDoorsAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._isFirstDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._isLastDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._notifyOrRemoveOrDelay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isAdding", 
      "isStateChanged", 
      "isDelayed"
    ], 
    "code_flags": 16395, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._startFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._stopFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener._tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.DoorsAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/listeners.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.IAdventCalendarController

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

### advent_calendar.notification.listeners.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController", 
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

### advent_calendar.notification.listeners.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

### advent_calendar.notification.listeners.IItemsCache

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

### advent_calendar.notification.listeners.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

### advent_calendar.notification.listeners.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IItemsCache", 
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

### advent_calendar.notification.listeners.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IItemsCache", 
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

### advent_calendar.notification.listeners.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

### advent_calendar.notification.listeners.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IItemsCache", 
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

### advent_calendar.notification.listeners.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.IItemsCache", 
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

### advent_calendar.notification.listeners.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

### advent_calendar.notification.listeners.MIN_AVAILABLE_DOORS_REQUIRED_FOR_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.notification.listeners.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "LOOTBOX_SYSTEM_START", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.notification.listeners.NotificationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

NotificationData(entityID, savedData, priorityLevel, entity)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar.notification.listeners.NotificationData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.NotificationData", 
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

### advent_calendar.notification.listeners.NotificationData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new NotificationData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.NotificationData", 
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

### advent_calendar.notification.listeners.NotificationData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new NotificationData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.NotificationData", 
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

### advent_calendar.notification.listeners.NotificationData.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

### advent_calendar.notification.listeners.NotificationData.entityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

### advent_calendar.notification.listeners.NotificationData.priorityLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

### advent_calendar.notification.listeners.NotificationData.savedData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

### advent_calendar.notification.listeners.NotificationPriorityLevel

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

### advent_calendar.notification.listeners.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.NotificationPriorityLevel", 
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

### advent_calendar.notification.listeners.SimpleNotifier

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

### advent_calendar.notification.listeners.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.listeners.SimpleNotifier", 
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

### advent_calendar.notification.listeners.getAdventCalendarSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.listeners.getDoorState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.notification.listeners.setAdventCalendarSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 135, 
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

- advent_calendar.notification.listeners.AdventCalendar — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.notification.listeners.AvailableDoorsNotificationState — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.notification.listeners.BaseReminderListener — DECLARES_METHOD → advent_calendar.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener — DECLARES_METHOD → advent_calendar.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener — DECLARES_METHOD → advent_calendar.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener — DECLARES_METHOD → advent_calendar.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener — DECLARES_METHOD → advent_calendar.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener — DECLARES_METHOD → advent_calendar.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener — DECLARES_METHOD → advent_calendar.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener — DECLARES_METHOD → advent_calendar.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- advent_calendar.notification.listeners.DoorState — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.notification.listeners.DoorsAvailableDecorator — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableDecorator._DoorsAvailableDecorator__makeEntity (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableDecorator — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableDecorator._DoorsAvailableDecorator__makeSettings (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableDecorator — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableDecorator.getGroup (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableDecorator — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableDecorator.getType (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._cancelPopUpNotificationCallback (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._createDecorator (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._createNotificationData (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._getFinalDayDelta (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._getNotificationInfo (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._isFirstDayPostEvent (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._isLastDayPostEvent (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._notifyOrRemoveOrDelay (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._startFinalDayNotifier (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._stopFinalDayNotifier (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener._tryNotify (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener.start (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.listeners.DoorsAvailableListener.stop (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_METHOD → advent_calendar.notification.listeners.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.notification.listeners.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.notification.listeners.IItemsCache — DECLARES_METHOD → advent_calendar.notification.listeners.IItemsCache.fini (Runtime class dictionary)
- advent_calendar.notification.listeners.IItemsCache — DECLARES_METHOD → advent_calendar.notification.listeners.IItemsCache.init (Runtime class dictionary)
- advent_calendar.notification.listeners.IItemsCache — DECLARES_METHOD → advent_calendar.notification.listeners.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar.notification.listeners.IItemsCache — DECLARES_METHOD → advent_calendar.notification.listeners.IItemsCache.update (Runtime class dictionary)
- advent_calendar.notification.listeners.IItemsCache — DECLARES_PROPERTY → advent_calendar.notification.listeners.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar.notification.listeners.IItemsCache — DECLARES_PROPERTY → advent_calendar.notification.listeners.IItemsCache.items (Runtime property descriptor)
- advent_calendar.notification.listeners.IItemsCache — DECLARES_PROPERTY → advent_calendar.notification.listeners.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar.notification.listeners.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar.notification.listeners.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.notification.listeners.NotificationData — DECLARES_METHOD → advent_calendar.notification.listeners.NotificationData._asdict (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationData — DECLARES_METHOD → advent_calendar.notification.listeners.NotificationData._make (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationData — DECLARES_METHOD → advent_calendar.notification.listeners.NotificationData._replace (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationData — DECLARES_PROPERTY → advent_calendar.notification.listeners.NotificationData.entity (Runtime property descriptor)
- advent_calendar.notification.listeners.NotificationData — DECLARES_PROPERTY → advent_calendar.notification.listeners.NotificationData.entityID (Runtime property descriptor)
- advent_calendar.notification.listeners.NotificationData — DECLARES_PROPERTY → advent_calendar.notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- advent_calendar.notification.listeners.NotificationData — DECLARES_PROPERTY → advent_calendar.notification.listeners.NotificationData.savedData (Runtime property descriptor)
- advent_calendar.notification.listeners.NotificationData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar.notification.listeners.NotificationPriorityLevel — DECLARES_METHOD → advent_calendar.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.notification.listeners.SimpleNotifier — DECLARES_METHOD → advent_calendar.notification.listeners.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- advent_calendar.notification.listeners.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- advent_calendar.notification.listeners — IMPORTS → BigWorld (Runtime module namespace reference)
- advent_calendar.notification.listeners — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar.notification.listeners — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- advent_calendar.notification.listeners — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:02Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 85 relationships.
